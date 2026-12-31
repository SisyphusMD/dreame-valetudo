# renovate: datasource=docker depName=homebrew/brew
FROM homebrew/brew:latest@sha256:b0072bfdebf5934ae24b93b44a1928a88057399b3283ffa0177bb86084fdedfd AS smoke

# build-tarball.sh rebuilds the source tarball via python3 to verify the formula digest; the brew
# image ships without any python.
#
# The image also ships an apt source for the GitHub CLI whose signing key is baked in at image
# build time. When GitHub rotates that key, `apt-get update` refuses the whole index and nothing
# installs — for a repository this smoke never uses. Dropped rather than re-keyed: gh plays no
# part here, and fetching a fresh keyring would trade one stale pin for a live network trust. Every
# other added source goes with it (today git's, on Launchpad): python3 comes from Ubuntu's own list,
# /etc/apt/sources.list, and an outage of a source nothing here uses would fail the refresh below.
#
# Refresh and install are retried together: Ubuntu's servers now and then serve an index that does
# not match its files, and an install tried again on that index fails the same way. Error-Mode makes
# a partly failed refresh an error; apt otherwise only warns about some of them.
USER root
COPY packaging/retry.sh /retry
RUN rm -f /etc/apt/sources.list.d/*.list \
  && printf '%s\n' 'Acquire::Retries "3";' 'APT::Update::Error-Mode "any";' > /etc/apt/apt.conf.d/99retries \
  && /retry 5 sh -c 'apt-get update -qq && apt-get install -y -qq --no-install-recommends python3' \
  && rm -rf /var/lib/apt/lists/*
USER linuxbrew

WORKDIR /work
COPY --chown=linuxbrew:linuxbrew . /work
USER linuxbrew
ARG TEST_TAG
# Injected by the caller, not hardcoded: this also builds on GitHub's hosted runners, which are not
# on the network the mirror lives on. Empty means upstream. It must be ARTIFACT_DOMAIN and not
# BOTTLE_DOMAIN - the latter makes Homebrew ask for a legacy flat file the registry does not serve,
# so every bottle 404s and falls back, mirroring nothing while looking configured.
#
# The retry count rises with it, and only with it. A pull-through registry buffers an entry from
# upstream before it sends any of it, so one nobody has fetched yet goes quiet while it syncs:
# measured at about 21s from a runner, against the roughly 7s Homebrew's default three tries allow.
# Each further try also gives the registry longer to finish, so the same fetch succeeds once warm -
# a 170MB bottle already synced serves in about 2s. Upstream needs none of this: it streams
# immediately.
#
# The token is what makes a mirror MISS survivable. Homebrew normally sends
# `Authorization: Bearer QQ==`, the anonymous credential for public GitHub Packages, but it
# suppresses that header once ARTIFACT_DOMAIN is set with no registry credentials - so a bottle the
# mirror cannot serve falls back to ghcr.io bare and gets a 401 rather than the bottle. QQ== is that
# same anonymous bearer, restored explicitly; ghcr.io answers 200 for it and the mirror ignores it.
ARG BREW_MIRROR=

RUN [ -z "$BREW_MIRROR" ] || { export HOMEBREW_ARTIFACT_DOMAIN="$BREW_MIRROR"; export HOMEBREW_CURL_RETRIES=8; export HOMEBREW_DOCKER_REGISTRY_TOKEN=QQ==; }; \
 brew update \
 && test -n "$TEST_TAG" \
 && bash packaging/test-homebrew-formula.sh "$TEST_TAG" \
 && touch /home/linuxbrew/homebrew-smoke-passed

FROM scratch AS result
COPY --from=smoke /home/linuxbrew/homebrew-smoke-passed /homebrew-smoke-passed
