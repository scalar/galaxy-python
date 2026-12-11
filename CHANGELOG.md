# Changelog

## [0.5.0](https://github.com/scalar/galaxy-python/compare/v0.4.0...v0.5.0) (2026-12-11)


### ⚠ BREAKING CHANGES

* **api:** 3 breaking changes to the SDK surface.
    - response-shape `POST celestial-bodies→|Satellite.orbit` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - request-shape `POST planets.satellites[].orbit` — untyped in before, typed in the other (review: direction-dependent; read the hunk)
    - request-shape `PUT planets/{p}.satellites[].orbit` — untyped in before, typed in the other (review: direction-dependent; read the hunk)

### Features

* **api:** update SDK surface (10 changes) ([1bd5bee](https://github.com/scalar/galaxy-python/commit/1bd5beeb6de351f2b26a27f2f305f211a031c064))
* **api:** update SDK surface (9 changes) ([9b6f7a7](https://github.com/scalar/galaxy-python/commit/9b6f7a74ef8963feb9c8540203a1fe54af77adf1))


### Chores

* **api:** update generated SDK content ([6b74ebf](https://github.com/scalar/galaxy-python/commit/6b74ebfe5741d90c6ece4ec38e9cd04e77e5c149))
* **api:** update generated SDK content ([f1021ed](https://github.com/scalar/galaxy-python/commit/f1021ed34e028076044910c4bc08c2af21b13a12))
* **api:** update generated SDK content ([e06ca2b](https://github.com/scalar/galaxy-python/commit/e06ca2b1edb2ffc1d9a416c55a0473af9775be92))

## [0.4.0](https://github.com/scalar/galaxy-python/compare/v0.3.2...v0.4.0) (2026-11-25)


### ⚠ BREAKING CHANGES

* **api:** 2 breaking changes to the SDK surface.
    - Response of `planets.list` changed from `paginated_resource` to an unnamed `application/json` body.
    - Removed schema `paginated_resource`.
* **api:** 5 breaking changes to the SDK surface.
    - Removed operation `planets.listAllData` (`GET /planets`).
    - Removed operation `planets.delteImage` (`POST /planets/{planetId}/image`).
    - Removed schema `ListAllDataResponseHeaders`.
    - Removed schema `DelteImageResponseHeaders`.
    - Removed schema `DelteImageStatus400ResponseHeaders`.

### Features

* **api:** remove operation planets.listAllData (+9 more changes) ([90d5509](https://github.com/scalar/galaxy-python/commit/90d550954fcc7440ca6d29f4de733844a887d052))
* **api:** update response of planets.list (+2 more changes) ([b1f6475](https://github.com/scalar/galaxy-python/commit/b1f647588fd6c7684a911894a8f83db8e216e8be))


### Chores

* **api:** regenerate SDK ([26e65b9](https://github.com/scalar/galaxy-python/commit/26e65b92db265dbf89e30830f46166b7db09efa8))
* **api:** regenerate SDK ([89ae96d](https://github.com/scalar/galaxy-python/commit/89ae96d3d7ed32cbe33a16ea551ebe771d4acf64))
* **api:** update generated SDK content ([be4d0e3](https://github.com/scalar/galaxy-python/commit/be4d0e33c63b0cd19ccaf4b5860391b3f26606e4))

## [0.3.2](https://github.com/scalar/galaxy-python/compare/v0.3.1...v0.3.2) (2026-10-07)


### Chores

* **api:** regenerate SDK ([8302c02](https://github.com/scalar/galaxy-python/commit/8302c025d93d3902f00c40942bda90756fabe2a3))
* **api:** regenerate SDK ([cf25ce3](https://github.com/scalar/galaxy-python/commit/cf25ce31d5f1e4243352fa3cc27037e1f367d609))
* **api:** update generated SDK content ([1c1009d](https://github.com/scalar/galaxy-python/commit/1c1009dbce898cfbfda1a304f9096b2e1d6dd7f9))

## [0.3.1](https://github.com/scalar/galaxy-python/compare/v0.3.0...v0.3.1) (2026-09-15)


### ⚠ BREAKING CHANGES

* **api:** 3 breaking changes to the SDK surface.
    - Property `planet.habitabilityIndex` type changed from `number<float>` to `number<float>`.
    - Property `planet.physicalProperties` type changed from `object` to `object`.
    - Property `planet.atmosphere` type changed from `Array<object>` to `Array<object>`.

### Features

* **api:** update property planet.habitabilityIndex (+3 more changes) ([d13d692](https://github.com/scalar/galaxy-python/commit/d13d6924e0ac598bf7b9ae53dfee2d3648d597c1))


### Chores

* **api:** regenerate SDK ([c83f53e](https://github.com/scalar/galaxy-python/commit/c83f53eacd51c58ddd59f4ec94693f947b71694a))
* **api:** regenerate SDK ([c9ecb15](https://github.com/scalar/galaxy-python/commit/c9ecb1505b78dae1c365af49b3471faad18e48b6))
* **api:** update generated SDK content ([39f800d](https://github.com/scalar/galaxy-python/commit/39f800dceb4381e9ecadf9c4d3aa3269c77161bf))
* release 0.3.1 ([dc89444](https://github.com/scalar/galaxy-python/commit/dc8944438ab9e6c25c3e8ae126ca1be3314285cb))
* release 0.3.1 ([ecd956e](https://github.com/scalar/galaxy-python/commit/ecd956ebd75dfa41ba928d7064a41b946711248a))

## [0.3.0](https://github.com/scalar/galaxy-python/compare/v0.2.1...v0.3.0) (2026-08-28)


### ⚠ BREAKING CHANGES

* **api:** Removed environment `responds_with_your_request_data`.
* **api:** 3 breaking changes to the SDK surface.
    - Removed operation `planets.uploadImage` (`POST /planets/{planetId}/image`).
    - Removed schema `UploadImageResponseHeaders`.
    - Removed schema `UploadImageStatus400ResponseHeaders`.

### Features

* **api:** remove operation planets.uploadImage (+6 more changes) ([988f4f1](https://github.com/scalar/galaxy-python/commit/988f4f1baddcf265f99ded5fb0ab0672acba74ce))
* **api:** update SDK surface (2 changes) ([ea460eb](https://github.com/scalar/galaxy-python/commit/ea460eb3b604fa91f07a13037c1c23dbd6e7ff46))


### Chores

* **api:** regenerate SDK ([6d667ae](https://github.com/scalar/galaxy-python/commit/6d667aec39db196cc0568c94e14a048498c09a5e))
* **api:** regenerate SDK ([6d8385a](https://github.com/scalar/galaxy-python/commit/6d8385a6460f127c363d3586233cf1c378537a27))
* **api:** regenerate SDK ([a467cce](https://github.com/scalar/galaxy-python/commit/a467cce81af45aa31c3333e5b76d603cae853456))
* **api:** update generated SDK content ([82b71a4](https://github.com/scalar/galaxy-python/commit/82b71a4001d4d3aee107eaf80886c49ee35a255f))
* **api:** update generated SDK content ([bfc6022](https://github.com/scalar/galaxy-python/commit/bfc60224b758602477ba6bc702fc9db8657d9150))

## [0.2.1](https://github.com/scalar/galaxy-python/compare/v0.2.0...v0.2.1) (2026-08-07)


### Chores

* **api:** regenerate SDK ([2674c94](https://github.com/scalar/galaxy-python/commit/2674c946e4ce298f49bfd090b137c73d5febbc61))
* **api:** regenerate SDK ([76d535c](https://github.com/scalar/galaxy-python/commit/76d535c551d032bb9aba85a256256d1618d5a7e3))

## [0.2.0](https://github.com/scalar/galaxy-python/compare/v0.1.0...v0.2.0) (2026-08-04)


### Features

* **api:** initial SDK generation ([58d8cfb](https://github.com/scalar/galaxy-python/commit/58d8cfb76a33e179160d14b46607ebedea60f239))


### Chores

* **api:** update generated SDK content ([cb542d1](https://github.com/scalar/galaxy-python/commit/cb542d1c95b404ad928bba1deace7ec45defeb23))
