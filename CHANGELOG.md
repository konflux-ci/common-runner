# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

*Nothing yet*.

## 6.0.0

Date: 2026-12-15

### Installed Software

- BREAKING: `retry` 1.0.1 => 2.0.0

`retry` now computes backoff delays with Bash integer arithmetic instead
of "bc". It now works on hosts without "bc" installed, such as the remote
build VMs used by build-vm-image, where a missing "bc" silently removed
all backoff and fired every retry attempt at once.
`RETRY_BASE_DELAY`, `RETRY_FACTOR` and `RETRY_MAX_TRIES` must now be
non-negative integers; fractional delays are no longer supported.
(https://redhat.atlassian.net/browse/KONFLUX-16521)

## 5.0.0

Date: 2026-12-10

This is a re-release of 4.1.0 with no changes, to correct a versioning mistake.

The 4.1.0 release updated the `containers-common` RPM version to 6.x.
This RPM ships common configuration files for container tools like Skopeo and Buildah.
Version 6 made breaking changes, see blog post: [Podman 6 Configuration File Changes].

The defaults shipped in the task-runner image work out of the box.
The changes will affect you if you're changing the configuration.

For example, the `/etc/containers/registries.conf` file no longer exists,
now it's at `/usr/share/containers/registries.conf`.
And editing the config files directly may be ineffective,
because options set in drop-in directories (e.g. `registries.conf.d`) take precedence.
See the [blog post][Podman 6 Configuration File Changes] for more details.

[Podman 6 Configuration File Changes]: https://blog.podman.io/2026/06/podman-6-configuration-file-changes/

## 4.1.0

> [!WARNING]
> A breaking change (`containers-common` 6.x) made it into this release unnoticed.
> The release is mistakenly versioned as 4.1.0, but should have been 5.0.0.

Date: 2026-12-08

### Installed Software

- BREAKING: `containers-common` 5.8-2.el10 => 6.1-2.el10_3
- BREAKING: `containers-common-extra` 5.8-2.el10 => 6.1-2.el10_3
- `fuse-overlayfs` 1.16-1.el10_1 => 1.17-1.el10
- `huggingface-hub` 2.3.0 => 2.5.0
- `oras` 1.3.6 => 1.4.0
- `skopeo` 1.22.2-6.el10_2 => 1.24.1-1.el10_3
- `syft` 1.55.0 => 1.57.2
- `tkn` 0.46.2 => 0.47.0
- `awscli` 1.46.2 => 1.46.3
- `buildah` 1.46.0 => 1.46.1
- `coreutils-single` 9.5-8.el10_2.1 => 9.5-14.el10_3
- `cosign` 3.1.3 => 3.1.6
- `curl` 8.12.1-4.el10_2.7 => 8.12.1-9.el10_3
- `gawk` 5.3.0-6.el10_2.1 => 5.3.0-7.el10
- `git-core` 2.52.0-1.el10 => 2.52.1-1.el10_3
- `git-lfs` 3.7.1-5.el10_2.7 => 3.7.1-7.el10_3
- `jq` 1.7.1-11.el10_2.2 => 1.7.1-13.el10_3
- `kubectl` 1.37.2 => 1.37.3
- `olot` 1.2.1 => 1.2.2
- `openssh-clients` 9.9p1-29.el10_2 => 9.9p1-34.el10_3
- `openssl` 3.5.8-2.el10_2 => 3.5.9-1.el10_3
- `python3` 3.12.15-1.el10_2 => 3.12.16-3.el10_3
- `retry` 1.0.0 => 1.0.1
- `rpm` 4.19.1.1-23.el10 => 4.19.1.1-29.el10_3
- `rsync` 3.5.0-3.el10_2 => 3.5.0-4.el10_3
- `select-oci-auth` 1.0.0 => 1.0.1
- `subscription-manager` 1.30.12-1.el10 => 1.30.16-1.el10
- `yq` 4.54.1 => 4.54.3

## 4.0.0

Date: 2026-11-03

### Installed Software

- BREAKING: `huggingface-hub` 1.29.0 => 2.3.0
- `buildah` 1.45.0 => 1.46.0
- `conftest` 0.69.0 => 0.71.1
- `crun` 1.27-2.el10_2 => 1.30.1-2.el10_2
- `rsync` 3.4.4-1.el10_2 => 3.5.0-3.el10_2
- `syft` 1.51.1 => 1.55.0
- `yq` 4.53.6 => 4.54.1
- `awscli` 1.46.1 => 1.46.2
- `coreutils-single` 9.5-8.el10_2 => 9.5-8.el10_2.1
- `curl` 8.12.1-4.el10_2.4 => 8.12.1-4.el10_2.7
- `gawk` 5.3.0-6.el10 => 5.3.0-6.el10_2.1
- `git-lfs` 3.7.1-5.el10_2.6 => 3.7.1-5.el10_2.7
- `kubectl` 1.37.0 => 1.37.2
- `openssh-clients` 9.9p1-25.el10_2 => 9.9p1-29.el10_2
- `openssl` 3.5.5-6.el10_2 => 3.5.8-2.el10_2
- `oras` 1.3.4 => 1.3.6
- `python3` 3.12.14-1.el10_2 => 3.12.15-1.el10_2
- `skopeo` 1.22.2-2.el10_2 => 1.22.2-6.el10_2
- `tkn` 0.46.0 => 0.46.2

### Fixed

- Fixed race condition in `retry.sh` where stderr pattern matching could run before output was fully written.([#270](https://github.com/konflux-ci/task-runner/pull/270))
- Fixed broken `make pip-requirements` Makefile target that referenced a deleted script (`scripts/dedupe-requirements-build.py`).([#281](https://github.com/konflux-ci/task-runner/pull/281))


## 3.3.0

Date: 2026-10-02

### Installed Software

- `opm` added (1.74.0)

### Added

- Added `opm` (Operator Package Manager) for building and managing OLM operator catalogs.

## 3.2.0

Date: 2026-09-08

### Installed Software

- `awscli` 1.45.46 => 1.46.1
- `buildah` 1.44.0 => 1.45.0
- `conftest` 0.68.2 => 0.69.0
- `huggingface-hub` 1.23.0 => 1.29.0
- `kubectl` 1.36.2 => 1.37.0
- `syft` 1.46.0 => 1.51.1
- `tkn` 0.44.2 => 0.46.0
- `cosign` 3.1.1 => 3.1.3
- `curl` 8.12.1-4.el10 => 8.12.1-4.el10_2.4
- `openssh-clients` 9.9p1-23.el10_2 => 9.9p1-25.el10_2
- `oras` 1.3.3 => 1.3.4
- `python3` 3.12.13-2.el10_2.1 => 3.12.14-1.el10_2
- `tar` 1.35-11.el10 => 1.35-13.el10_2
- `yq` 4.53.3 => 4.53.6

## 3.1.2

Date: 2026-08-13

### Installed Software

- `olot` 1.2.0 => 1.2.1

## 3.1.1

Date: 2026-08-03

### Fixed

- Re-trigger the Konflux on-push release pipeline. After [#239](https://github.com/konflux-ci/task-runner/pull/239),
  `VERSION` was already `3.1.0` on `main`, but the top commit only fixed the
  `setuptools-scm` lockfile dedupe and did not change `VERSION`, so
  `"VERSION".pathChanged()` did not fire and `quay.io/konflux-ci/task-runner:3.1.0`
  was never published. Image contents are unchanged from 3.1.0 (`olot` 1.2.0).

## 3.1.0

Date: 2026-07-30

### Installed Software

- `olot` 1.1.0 => 1.2.0

## 3.0.0

Date: 2026-07-29

### Installed Software

- `olot` 0.1.18 => 1.1.0

## 2.1.0

Date: 2026-07-08

### Installed Software

- `git-lfs` added (3.7.1-5.el10_2.5)
- `cosign` 3.0.5 => 3.1.1
- `huggingface-hub` 1.17.0 => 1.22.0
- `oc` 4.21.0 => 4.22.0
- `syft` 1.44.0 => 1.46.0
- `awscli` 1.45.18 => 1.45.40
- `coreutils-single` 9.5-7.el10 => 9.5-8.el10_2
- `kubectl` 1.36.1 => 1.36.2
- `olot` 0.1.17 => 0.1.18
- `openssl` 3.5.5-3.el10_2 => 3.5.5-4.el10_2
- `rsync` 3.4.1-6.el10_2 => 3.4.4-1.el10_2
- `skopeo` 1.22.2-1.el10_2 => 1.22.2-2.el10_2
- `tkn` 0.44.1 => 0.44.2
- `yq` 4.53.2 => 4.53.3

### Added

- Added `git-lfs` to support cloning LFS-enabled repositories in the
  [git-clone] task and its derived production variants.

[git-clone]: https://github.com/konflux-ci/build-definitions/tree/main/task/git-clone

## 2.0.0

Date: 2026-06-16

Major version upgrade of cosign

### Installed Software

- `cosign` 2.6.3 => 3.0.5

## 1.8.1

Date: 2026-06-05

Re-release of 1.8.0 with no changes. The 1.8.0 release did not trigger CI pipelines.

## 1.8.0

> [!WARNING]
> This release did not properly trigger CI pipelines, re-released as 1.8.1.

Date: 2026-06-05

### Installed Software

- `buildah` 1.43.1 => 1.44.0
- `git-core` 2.47.3-1.el10_0 => 2.52.0-1.el10
- `huggingface-hub` 1.13.0 => 1.17.0
- `kubectl` 1.35.2 => 1.36.1
- `skopeo` 1.20.0-3.el10_1 => 1.22.2-1.el10_2
- `awscli` 1.45.2 => 1.45.18
- `coreutils-single` 9.5-6.el10 => 9.5-7.el10
- `crun` 1.27-1.el10_1 => 1.27-2.el10_2
- `curl` 8.12.1-2.el10_1.2 => 8.12.1-4.el10
- `jq` 1.7.1-11.el10_1.0.2 => 1.7.1-11.el10_2.2
- `openssh-clients` 9.9p1-14.el10_1 => 9.9p1-23.el10_2
- `openssl` 3.5.1-7.el10_1 => 3.5.5-3.el10_2
- `oras` 1.3.0 => 1.3.2
- `python3` 3.12.12-3.el10_1.3 => 3.12.13-2.el10_2
- `rpm` 4.19.1.1-20.el10 => 4.19.1.1-23.el10
- `rsync` 3.4.1-2.el10_1.2 => 3.4.1-6.el10_2
- `sed` 4.9-3.el10 => 4.9-5.el10
- `subscription-manager` 1.30.10.1-1.el10_1 => 1.30.12-1.el10
- `tar` 1.35-9.el10_1 => 1.35-11.el10

### Changed

- Buildah configuration:
  - Set `engine.image_copy_tmp_dir = <containers storage path>` in [containers.conf]
    to work around [buildah#6892]. This results in some temporary files being written
    to the storage root (`/var/lib/containers/storage` for the root user).
    Buildah does seem to clean them up after every build.

### Known Issues

- Buildah:
  - `BUILDAH_ISOLATION=oci` doesn't work due to [buildah#6891]. If you're overriding
    the task-runner default (`BUILDAH_ISOLATION=chroot`), please use `rootless` instead.
  - Due to [buildah#6890], `buildah build` is unable to fall back to `fuse-overlayfs`
    when the kernel-native overlay implementation is unavailable. Please see
    [docs/buildah.md](docs/buildah.md) for guidance on how to enable native overlay
    or alternatives.
  - When running the task-runner container as root with `CAP_SYS_ADMIN` privileges,
    buildah will fail to pull images with opaque whiteouts ([buildah#6903]).
    The same applies when running buildah under `unshare --map-root-user` in an
    otherwise unprivileged container, since this also grants `CAP_SYS_ADMIN` to buildah.
    For the unshare case, a workaround can be to first `buildah pull` the required images
    without using unshare before running `buildah build`.

[containers.conf]: https://www.mankier.com/5/containers.conf
[buildah#6890]: https://github.com/podman-container-tools/buildah/issues/6890
[buildah#6891]: https://github.com/podman-container-tools/buildah/issues/6891
[buildah#6892]: https://github.com/podman-container-tools/buildah/issues/6892
[buildah#6903]: https://github.com/podman-container-tools/buildah/issues/6903

## 1.7.0

Date: 2026-05-14

### Installed Software

- `openssh-clients` added (9.9p1-14.el10_1)
- `rsync` added (3.4.1-2.el10_1.2)
- `subscription-manager` added (1.30.10.1-1.el10_1)
- `awscli` 1.44.49 => 1.45.2
- `conftest` 0.66.0 => 0.68.2
- `crun` 1.23.1-1.el10_0 => 1.27-1.el10_1
- `huggingface-hub` 1.7.1 => 1.13.0
- `syft` 1.42.1 => 1.44.0
- `yq` 4.52.2 => 4.53.2
- `buildah` 1.43.0 => 1.43.1
- `cosign` 2.6.2 => 2.6.3
- `jq` 1.7.1-11.el10 => 1.7.1-11.el10_1.0.2
- `olot` 0.1.16 => 0.1.17
- `python3` 3.12.12-3.el10_1.1 => 3.12.12-3.el10_1.3
- `tkn` 0.44.0 => 0.44.1

### Added

- `rsync`, `ssh` and `subscription-manager`
- The container image now has a floating `v1` tag pointing to the latest 1.x release:
  [`quay.io/konflux-ci/task-runner:v1`](https://quay.io/konflux-ci/task-runner:v1)

### Fixed

- The `version` label in the container image is now correct
  (previously, this label was inherited from the UBI base image)

## 1.6.0

Date: 2026-03-24

- `huggingface-hub` added (1.7.1)
- `olot` added (0.1.16)
- `python3` 3.12.12-3.el10_1 => 3.12.12-3.el10_1.1

## 1.5.0

Date: 2026-03-13

- `buildah` 1.42.2 => 1.43.0
- `tkn` 0.43.0 => 0.44.0
- `awscli` 1.44.29 => 1.44.49
- `skopeo` 1.20.0-2.el10_1 => 1.20.0-3.el10_1

## 1.4.1

Date: 2026-02-19

### Fixed

Version 1.4.0 had mismatched RPM versions between architectures, which prevented
the release from succeeding. Re-generated RPM lockfiles to resolve this mismatch.

## 1.4.0

> [!WARNING]
> This release was unsuccessful, see 1.4.1 instead.

Date: 2026-02-19

- `syft` 1.41.1 => 1.42.1
- `curl` 8.12.1-2.el10 => 8.12.1-2.el10_1.2
- `python3` 3.12.12-1.el10_1 => 3.12.12-3.el10_1

## 1.3.0

Date: 2026-02-03

- `syft` 1.39.0 => 1.41.1
- `yq` 4.50.1 => 4.52.2
- `awscli` 1.44.12 => 1.44.29
- `cosign` 2.6.1 => 2.6.2
- `openssl` 3.5.1-5.el10_1 => 3.5.1-7.el10_1
- Set default `WORKDIR` to `/home/taskuser` (previously `/`).


## 1.2.0

Date: 2026-01-21

- `buildah` added (1.42.2)
- `crun` added (1.23.1-1.el10_0)
- `fuse-overlayfs` added (1.16-1.el10_1)

Note that using `buildah` may require extra configuration on the user's side.
See [docs/buildah.md](./docs/buildah.md) for more details.

## 1.1.1

Date: 2026-01-14

- Create a non root `taskuser` user to run task pod with.
- Set `HOME` environment variable to `/home/taskuser`
  and allow access to it to all users in the `root` group to avoid permission issues.
  It's needed in case the orchestrator changes user ID the container runs with.
  This is also important for Tekton credentials propagation into the task pods.
- `openssl` 3.5.1-4.el10_1 => 3.5.1-5.el10_1

## 1.1.0

Date: 2026-01-08

- `awscli` added (1.44.12)
- `conftest` 0.65.0 => 0.66.0
- `syft` 1.38.2 => 1.39.0
- `python3` 3.12.11-3.el10 => 3.12.12-1.el10_1
- `tar` 1.35-7.el10 => 1.35-9.el10_1

## 1.0.0

Date: 2025-12-19

- `bc` added (1.07.1-23.el10)
- `retry` added (1.0.0)
- `select-oci-auth` added (1.0.0)
- `kubectl` 1.34.3 => 1.35.0
- `yq` 4.49.2 => 4.50.1
- `skopeo` 1.20.0-1.el10 => 1.20.0-2.el10_1

With the addition of the `retry` and `select-oci-auth` tools (more info in the
Local Tools section in the README), the runner image is now a true drop-in replacement
for the `quay.io/konflux-ci/appstudio-utils` image (and many other Task images).

This marks the 1.0.0 release of the image (which is backwards compatible with 0.x).

## 0.2.0

Date: 2025-12-11

- `kubectl` 1.34.2 => 1.34.3
- `syft` 1.38.0 => 1.38.2

### Added

- s390x and ppc64le builds of the container image

## 0.1.0

Date: 2025-12-10

The initial release of the task-runner image! 🎉

### Added

- All the software listed in
  <https://github.com/konflux-ci/task-runner/blob/v0.1.0/Installed-Software.md>
