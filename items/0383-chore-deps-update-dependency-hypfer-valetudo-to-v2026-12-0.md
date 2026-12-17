# #383 chore(deps): update dependency hypfer/valetudo to v2026.12.0

- Kind: pull, state: closed, by renovate, created 2026-12-15T14:06:37-08:00
- Labels: merge-queue; milestone: none
- refs/pull/383/head -> main, merged: True

This PR contains the following updates:

| Package | Update | Change |
|---|---|---|
| [Hypfer/Valetudo](https://github.com/Hypfer/Valetudo) | minor | `2026.10.0` → `2026.12.0` |

`VALETUDO_SHA256` is refreshed automatically from the release assets; `test_constants.py` fails if a digest and its version comment ever disagree.

---

### Release Notes

<details>
<summary>Hypfer/Valetudo</summary>

### [`v2026.12.0`](https://github.com/Hypfer/Valetudo/releases/tag/2026.12.0): Valetudo 2026.12.0

[Compare Source](https://github.com/Hypfer/Valetudo/compare/2026.10.0...2026.12.0)

<div align="center">
    <img src="https://raw.githubusercontent.com/Hypfer/Valetudo/master/assets/logo/valetudo_logo_with_name.svg" width="800" alt="valetudo">
    <p align="center"><h2>2026.12.0</h2></p>
</div>

A maintenance release to wrap up the year

### Valetudo 2026.12.0

What a year, huh? What an incredibly exhausting year for being in tech.

#### Fixes

This release doesn't have much impressive stuff going on beyond the arguably impressive feat of not quitting this industry and throwing any internet-connected computer and/or the people in front of them into the ocean.

##### NodeJS v26

The bundled node runtime has been updated to v26.13.1, which should no longer trust eMudhra.
Not that that is much of a viable attack scenario, given that there is no auto updater nor even an automatic update check, but it's still fixed.

Additionally, this also fixes the memory leak we've been seeing on the midea bots that do not have a daily reboot.
It wasn't an issue of the Valetudo code nor its libs. I think the node runtime I've built was just a rather odd and seldomly used configuration.
However, upstream just fixed that while I wasn't looking, so *someone* must've noticed.

During the investigation of that, I've also found rather nonsensical defaults for this use-case in the library that de-/serializes mqtt packets, which made the Valetudo process maintain two sets of all possible 2-byte numbers in memory. That on armv7 ended up being like 1/4 of the whole RSS.
I do have to thank the clanker there for finding that, though only after violently forcing it to stop telling me that it cannot be investigated and start dumping process memory via /proc/self/mem.

##### Negative DIDs

Now that the dustfab is the canonical way of building rooted firmware images, I have somewhat more control over how the pieces of the system fit together.
One benefit of that is that the problem of having to manually edit negative DIDs is no longer one.

Any recent firmware built by the dustfab comes with a miio_client that gracefully handles those non-miio negative DIDs, and, starting with this Valetudo release, Valetudo will also just work with that.

This only became necessary as more and more bots with negative DIDs showed up, pushing it from "curious oddity" into "genuine widespread problem" territory.

##### Saving map annotations

Somewhere between me implementing V50 support in Valetudo and its actual release in Valetudo, a firmware update changed the behavior so that it wouldn't properly save map annotations as requested by the user. This was missed before the release, and led to some confusion, but was a rather straightforward fix.

Starting with this release, map annotations will save as expected.

#### Further changes

Beyond these fixes, I've done some cleanups to the docs. I've also added some quirks for the new bots.

Additionally, the frontend size was reduced and it was split, so that on slow bots such as the midea ones, one gets some nicer feedback when opening it.

#### The Dustfab

If you've used the dustfab, you might've encountered the doodle captcha either by it asking you to draw something or it asking you to guess what someone else drew. This is now my favorite aspect of this project, as it probably is the closest to a default of a wholesome human positive interaction it will ever get (minus the occasional dicks people draw).

Here's a collection of things people drew:

<img src="https://github.com/user-attachments/assets/8d9d9f0a-6282-4f29-919e-eede4e93db2f" />

(Tag yourself)

#### What else is going on?

By now I've been quite regularly getting the feedback that people read the release notes to read the release notes.
They don't care *that* much about the software, but they do care about the prose.

This is..uh..flattering, and I'm happy that my voice is being perceived as providing value there.
One can only talk so much about vacuum robots though.

Therefore, I've decided to act on these market signals and expand this venture beyond vacuum robots.

And by that I mean that I have one of those Web 1.0 linkdump things now, where I dump links, thoughts and links with thoughts attached to them.

You can find it here: <https://dump.hypfer.de>

It does come with an RSS feed, so you can actually hit that subscribe button and tell your clanker to wire it up to a solenoid that rings a bell or whatever.
The frequency so far has been "when I feel like there is something worth saying", which I'd like to keep exactly that way.

It by now has also been seeded with enough content that I suspect that you might find at least one thing that makes you go "huh, interesting".

The overarching goal being to have some curated thing I would personally want to read. This is only going to get more relevant as the sloppening continues.

#### Closing thoughts

LLMs truly became a thing this year. Even more of a thing than they did the year prior and the year prior to that.
They've democratized all kinds of things, with the latest big score being showing everyone just how little care one can get away with, and how weak society's defenses are against that.

Previously, slacking off by hacking the system was almost an art form done in quantities that the system could stomach.
Now everyone and their mother is forwarding claude's prose or audiovisual creations on every thinkable and unthinkable occasion.

The exhaustion is real, though, for me, it's less of the walls of prose that exhaust, and more the unresolved emotions due to lack of any kinetic consequences for that disrespect.
Everything is being strip-mined from all directions at the same time with zero consequences for anyone or anything.

OTOH, I do have to thank claude for letting me play GTA 6 without paying 2k€(!) for a PS5 Pro.
It and the various teenagers and young adults that may or may not end up in jail for vibing all that stuff.

Beyond finishing up the main quest there, I'm looking forward to Josh Otten's 2026 recap video.
That guy just keeps finding stuff I completely miss by completely ignoring most of social media.

I wish you happy holidays, happy new year, etc.
My new year's resolution will remain 3840x1600.

#### The usual

If you like this release or Valetudo in general, and/or you want me to look at more bots, you might want to consider donating:

<https://github.com/sponsors/Hypfer>

<https://builder.dontvacuum.me/donations.txt>

#### Autogenerated changelog

##### Features

- **vendor.dreame**: Map additional error codes [`6cde940`](http://github.com/Hypfer/Valetudo/commit/6cde940367439d69b7091446f7c038d455e162b2)
- **vendor.dreame**: More quirks for the V50 and Z60 [`c5f5075`](http://github.com/Hypfer/Valetudo/commit/c5f5075d4a72ca8d627f58ed712eab31c4e875ed)
- **vendor.dreame**: Add fan speed turbo quirk to V50 and Z60 [`e20d857`](http://github.com/Hypfer/Valetudo/commit/e20d85729f04d43b937455683587e56f8234a54d)
- **vendor.dreame**: More Mova Z60 model IDs [`0e29823`](http://github.com/Hypfer/Valetudo/commit/0e29823d0f97a5d0e439dee3a7ea1d567f9fecb0)
- **vendor.dreame**: More Mova V50 model IDs [`5ccb966`](http://github.com/Hypfer/Valetudo/commit/5ccb9662874fa18107518a6317d5d7eacef1879d)
- **ui**: Split the bundle for performance improvements invisible on home wifi [`13c262f`](http://github.com/Hypfer/Valetudo/commit/13c262f387979373f045fa1612c49dd9f74f417b)
- **vendor.dreame**: Another Z60 modelId variation [`50de90a`](http://github.com/Hypfer/Valetudo/commit/50de90ab1f17ee0562819afcaf4269cdc8c0eaac)
- **vendor.dreame**: Another V50 modelId variation [`92342eb`](http://github.com/Hypfer/Valetudo/commit/92342eb6fa72091929b1ebe2939e7b74e607f7e9)

##### Fixes

- **ui**: Fix PWA usage with basic auth enabled [`8f8ec1e`](http://github.com/Hypfer/Valetudo/commit/8f8ec1e383ffd2d7c6b9073f7799b26e353b3632)
- **vendor.dreame**: Newer firmwares demand one command per map annotation type [`27d79e8`](http://github.com/Hypfer/Valetudo/commit/27d79e825da418929821986366d2e8b55ac8279b)
- **mqtt**: Another culprit for unexpectly high memory usage [`4b7a64f`](http://github.com/Hypfer/Valetudo/commit/4b7a64ffdb0e30b89ddbc97ebe9d4647d5af9cfe)
- **ui**: Hide all empty subheaders in menubar [`fd91c6a`](http://github.com/Hypfer/Valetudo/commit/fd91c6aa7ea123a6a29e8127ce8e4b90be90fb60)
- **miio**: Treat dids like that one relative at christmas and pretend ignore their negativity [`209049b`](http://github.com/Hypfer/Valetudo/commit/209049bb90f63f4cf324e7e6d24590c442b50183)

##### Chores

- **release**: 2026.12.0 [`9769b5d`](http://github.com/Hypfer/Valetudo/commit/9769b5dcdbc633c6cf452a5e8ad75be845a0cdbc)
- **ui**: Bump caniuse-lite [`46632db`](http://github.com/Hypfer/Valetudo/commit/46632db5ac52fb3254bd9d9c02f92f397122135c)
- **build**: Bump to NodeJS v26.13.1 [`ba6e118`](http://github.com/Hypfer/Valetudo/commit/ba6e118b6ccfe688c645e13423044cda81fe0f5d)
- **ui**: Strip legacy woff font files from bundle to conserve space + bundle in map structure svgs [`c6953bd`](http://github.com/Hypfer/Valetudo/commit/c6953bd664c2cc44ca740d699e43d921cf8f8446)
- Time is monotonically moving in one direction [`24a20f1`](http://github.com/Hypfer/Valetudo/commit/24a20f1eed04c4aba90e006713e9d9b0e01d2a14)

</details>

---

### Configuration

📅 **Schedule**: (UTC)

- Branch creation
  - At any time (no schedule defined)
- Automerge
  - At any time (no schedule defined)

🚦 **Automerge**: Disabled by config. Please merge this manually once you are satisfied.

♻ **Rebasing**: Whenever PR is behind base branch, or you tick the rebase/retry checkbox.

🔕 **Ignore**: Close this PR and you won't be reminded about this update again.

---

 - [ ] <!-- rebase-check -->If you want to rebase/retry this PR, check this box

---

Refs #294: standing issue for dependency updates.

No tests: dependency pins and their generated files are checked by the existing build and test jobs.
<!--renovate-debug:eyJjcmVhdGVkSW5WZXIiOiI0NS4zOC4wIiwibGFiZWxzIjpbIm1lcmdlLXF1ZXVlIiwibWlub3ItdXBkYXRlIl0sInRhcmdldEJyYW5jaCI6Im1haW4iLCJ1cGRhdGVkSW5WZXIiOiI0NS4zOC4wIn0=-->


## forgejo-actions, 2026-12-15T14:07:02-08:00

<!-- ai-review -->
**AI review** of `5c03b8a570`: Clean Renovate minor bump of Valetudo 2026.10.0 → 2026.12.0: version constant, three SHA256 digests, and their version comments are updated consistently; the existing test_constants.py already pins the digest↔version relationship, so the `No tests:` annotation is justified.

No findings.

Disagree? Reply on this PR with your reasoning; the reviewer re-reads every reply.
<!-- ai-review-state W10= -->
