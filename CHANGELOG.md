# CHANGELOG



## [v0.11.0](https://github.com/dornech/equities-classifier/releases/tag/v0.11.0)  (2026-12-23) 

### Features

- Support new Morningstar data model for search result response
(['931bbe0'](https://github.com/dornech/equities-classifier/commit/931bbe0f9b1712b62dc54732b82016961f8c7d6e))
- Switch from finance-enums to iso10383 for market reference data
(['3fdcf53'](https://github.com/dornech/equities-classifier/commit/3fdcf53145feab346efde29c27b17a8ad1bdb3c0))

### Bug fixes

- Adjust release-drafter.yml and draft.yml for v8 of GitHub release-drafter
(['b712faa'](https://github.com/dornech/equities-classifier/commit/b712faa134792d2c5e745f1f7944a1bffa61421b))
- Update github.com/maresb/hatch-vcs-footgun-example to version 2.0 - fix test_version.py
(['3197609'](https://github.com/dornech/equities-classifier/commit/31976093474cf688d86aa3f9b07114e27b20a1c1))
- Update github.com/maresb/hatch-vcs-footgun-example to version 2.0 - fix version.py
(['3a3cadf'](https://github.com/dornech/equities-classifier/commit/3a3cadfbc59b81b2491688b215ef6daffef5bf48))
- Update github.com/maresb/hatch-vcs-footgun-example to version 2.0
(['eefcbb5'](https://github.com/dornech/equities-classifier/commit/eefcbb53ddcce947d605b01c3d7cef6fd99a642c))
- Add "fetch-depth: 0" to checkout macro in GitHub Actions
(['5e37c18'](https://github.com/dornech/equities-classifier/commit/5e37c18c63a68774abd089fc0dae53e0499a000a))

### Build system

- **deps**: Bump crazy-max/ghaction-github-labeler from 6.0.0 to 7.0.0
 (['1f0d392'](https://github.com/dornech/equities-classifier/commit/1f0d3926c700c1d6e2f0960959bbefd6e5c6d2fc))
- **deps**: Bump release-drafter/release-drafter from 7.6.0 to 7.11.0
 (['694e230'](https://github.com/dornech/equities-classifier/commit/694e230fecdbd27a5d6585fe471bed07f77ed1d5))
- **deps**: Fix dependabot.yml to avoid errors during execution
 (['0cd4428'](https://github.com/dornech/equities-classifier/commit/0cd4428fa0104cba36de7248a350f3f827871973))

### Chores

- Further improve description and metadata
(['7d70522'](https://github.com/dornech/equities-classifier/commit/7d7052233cb3721d2886304cb1ad2a3de1d556a9))
- Improve description and metadata
(['d01ead2'](https://github.com/dornech/equities-classifier/commit/d01ead234e6271529267523cada15ea77f4fa46f))
- Disable new docsig rules SIG305, SIG306 in pyproject.toml
(['d1f7294'](https://github.com/dornech/equities-classifier/commit/d1f7294e8a07f643d546b854b37a8dff577973b6))

## [v0.10.3](https://github.com/dornech/equities-classifier/releases/tag/v0.10.3)  (2026-09-11) 

### Bug fixes

- Improve name similarity checks to improve matching
(['760eb1b'](https://github.com/dornech/equities-classifier/commit/760eb1be8399abfd8fb3c991277e5f8bcc860c7f))
- Improve SeekingAlpha client and other editorial fixes
(['0bdf4c2'](https://github.com/dornech/equities-classifier/commit/0bdf4c2b546510b5d4e27e0c2ef05b8a94e6eec4))
- Improve MotelyFool and SeekingAlpha clients
(['fcd9ad3'](https://github.com/dornech/equities-classifier/commit/fcd9ad3c9af008291cfd78737db6754353058fd0))
- Improve matching
(['ccf7e65'](https://github.com/dornech/equities-classifier/commit/ccf7e65846f03bf45f61754d5171feb08e0b6de8))


## [v0.10.2](https://github.com/dornech/equities-classifier/releases/tag/v0.10.2)  (2026-09-09) 

### Bug fixes

- Improve matching
(['b9513aa'](https://github.com/dornech/equities-classifier/commit/b9513aa68662f30874409eb140e97ecc21ece9f8))
- Improve GUI caller, select data source depending on selected classification system
(['c093023'](https://github.com/dornech/equities-classifier/commit/c0930235ab473969a0a4aefeb542ab6112642fac))
- Improve retrieval of data
(['997f636'](https://github.com/dornech/equities-classifier/commit/997f63636252a6fe5b617f706ffe455c665813c9))
- Some fixes of test cases and reorg MotleyFool
(['073b799'](https://github.com/dornech/equities-classifier/commit/073b799b68cd73b373044ef0c3583e73d791d831))
- Slight change of HTML at MotleyFool
(['d13b049'](https://github.com/dornech/equities-classifier/commit/d13b04998817f63bcbdb89c3211cfb9475770d05))


## [v0.10.1](https://github.com/dornech/equities-classifier/releases/tag/v0.10.1)  (2026-09-08) 

### Bug fixes

- Various minor fixes
(['97ba0c0'](https://github.com/dornech/equities-classifier/commit/97ba0c071d6c531ffadb5b27d0e8a8bbce413418))


## [v0.10.0](https://github.com/dornech/equities-classifier/releases/tag/v0.10.0)  (2026-08-29) 

### Features

- Build and complete classification hierarchy information
(['8a65bdd'](https://github.com/dornech/equities-classifier/commit/8a65bdd35759b55257c3f862407d06690c2b3e76))
- Improved matching provider records including matching based on ticker-us
(['b903515'](https://github.com/dornech/equities-classifier/commit/b903515596d7f5ebde2fbb0406d805a8a6bbf9c9))

### Bug fixes

- Review motleyfool test fixtures to avoid initialization of Chrome browser in GitHub environment (usually causes error)
(['53ad873'](https://github.com/dornech/equities-classifier/commit/53ad87378df854938c2849d09aadde6dd65a885b))
- Fix classification test
(['6aff0c2'](https://github.com/dornech/equities-classifier/commit/6aff0c20fb0095f1f69b564ed4749273e09d99d5))
- Corrections for cli and processing flow
(['baec278'](https://github.com/dornech/equities-classifier/commit/baec27878f602f1da3b2b72add78aa895c34e793))
- Dummy nodes for classification
(['492722a'](https://github.com/dornech/equities-classifier/commit/492722a0d989afa37ea4df161fa52f662c19f4f4))
- Editorial changes and cleanups
(['f8897c7'](https://github.com/dornech/equities-classifier/commit/f8897c740171d8f521d52d631e2d1812971f9f6d))
- Re-read OpenFIGI to identify ticker-US if non-US-ticker was provided as source-identifier
(['cc29822'](https://github.com/dornech/equities-classifier/commit/cc29822d266a520768a17ee6898a07a2695b7c04))


## [v0.9.0](https://github.com/dornech/equities-classifier/releases/tag/v0.9.0)  (2026-08-28) 

### Features

- SeekingAlpha as new datasource and Ticker_US as identifier type incl. test cases
(['23c521c'](https://github.com/dornech/equities-classifier/commit/23c521c508c341959d983dc4f13ca99366320523))
- Yahoo as new datasource
(['6891085'](https://github.com/dornech/equities-classifier/commit/6891085906c8c162b1b4bd669bbed1d24178c42f))

### Bug fixes

- Fixes regarding test cases
(['28db4da'](https://github.com/dornech/equities-classifier/commit/28db4da705b841b217aaa3754a4781b6fde192c8))
- Add missing docstrings
(['1649d20'](https://github.com/dornech/equities-classifier/commit/1649d20ca77790ec90a18aef0fbdff899440e066))
- Minor error Morningstar client
(['466e581'](https://github.com/dornech/equities-classifier/commit/466e581a497a33faf43ba8648b84f3060d3d22d9))
- Improvements data provider clients
(['94b6f89'](https://github.com/dornech/equities-classifier/commit/94b6f890d004c5c081d5c814dd51b694ccbf6135))
- Improvements MotleyFool
(['4acc884'](https://github.com/dornech/equities-classifier/commit/4acc884e170733f56062915c602dfd158e4cef64))


## [v0.8.0](https://github.com/dornech/equities-classifier/releases/tag/v0.8.0)  (2026-08-20) 

### Features

- Country-postfix for tickers and fix comprehension in OpenFIGI and Morningstar incl. test cases
(['f22b785'](https://github.com/dornech/equities-classifier/commit/f22b78550d4c5f483dc6a7cbf6b4251b0031dd35))
- In-/output incl. test cases
(['88cf17b'](https://github.com/dornech/equities-classifier/commit/88cf17bcbc7aa90785f507156435a3b540db7a0a))

### Bug fixes

- Improve Morningstar selection regarding ticker processing
(['8393476'](https://github.com/dornech/equities-classifier/commit/8393476f3220f7d919f1505a78cae7e5c875aea9))
- Improve OpenFIGI record comprehension
(['112f5d2'](https://github.com/dornech/equities-classifier/commit/112f5d242f8650d4722cf56533bce37d1f843f2f))


## [v0.7.2](https://github.com/dornech/equities-classifier/releases/tag/v0.7.2)  (2026-08-18) 

### Bug fixes

- Further finetuning for Chrome test on GitHub
(['74c62e8'](https://github.com/dornech/equities-classifier/commit/74c62e82bb7517933834f6db2c34af84159cc203))
- Template improvements regarding optional browser tests, fixes
(['3d96bb0'](https://github.com/dornech/equities-classifier/commit/3d96bb0ca7e7c3fc60d981af9ac75c343fde04b8))
- Allow browser tests on GitHub Action by adding Chrome installer action, correct browser fixtures
(['b138254'](https://github.com/dornech/equities-classifier/commit/b1382548392c6a8e748e69a641fc1053fd1edb58))
- No testcases marked local considered in GitHub Action for build-test
(['5da374e'](https://github.com/dornech/equities-classifier/commit/5da374e5f30cef908fb41102d179c196903fcfbf))

### Testing



## [v0.7.1](https://github.com/dornech/equities-classifier/releases/tag/v0.7.1)  (2026-08-16) 

### Features

- Logging and some refinement on client error handling
(['5d704fb'](https://github.com/dornech/equities-classifier/commit/5d704fbb9173419cfcd0227ea4de655e8ef9aabe))
- Include py-gcis to enrich/validate GICS information from Motely Fool
(['053644e'](https://github.com/dornech/equities-classifier/commit/053644ebd911d10b6ee4a827588feef45fca95b0))

### Bug fixes

- Processflow - openfigi always first to ensure ISIN and ticker
(['0817aea'](https://github.com/dornech/equities-classifier/commit/0817aea2ca2e658fd3d5b75c58f5fc7b4eacfc03))
- Improve conftest.py
(['e026111'](https://github.com/dornech/equities-classifier/commit/e02611124cfdbaf7776bb82003ae84f0d40dab5d))


## [v0.7.0](https://github.com/dornech/equities-classifier/releases/tag/v0.7.0)  (2026-08-15) 

### Features

- Template improvements - reorganize/group tests, dependency check in pre-commit
(['5177f72'](https://github.com/dornech/equities-classifier/commit/5177f72c568867142d6309fc77972ee8ef3e7c71))
- Classification logic and integration into process flow core logic
(['5ccefb0'](https://github.com/dornech/equities-classifier/commit/5ccefb0f2204e6543cab6eb10e094f83334ca79b))
- Process flow core logic
(['150987c'](https://github.com/dornech/equities-classifier/commit/150987c932b3c2d9ce8dd3dc1e4382c21f215934))

### Bug fixes

- Docsig error in GitHub Action
(['4cb4222'](https://github.com/dornech/equities-classifier/commit/4cb422245bc23045a237008f948ad551b4677181))
- Partial redesign MotleyFoolClient to add Selenium mode, reorganize tests
(['5f1c42b'](https://github.com/dornech/equities-classifier/commit/5f1c42b3a7a9cc46a11e8d3c2d1a2fad82e5781c))
- Treat RUF, mypy and docsig errors occurring on GitHub
(['5a84a9d'](https://github.com/dornech/equities-classifier/commit/5a84a9d29bf8258722bcb9d72510db7fe9245f49))
- Treat RUF and mypy errors
(['1626007'](https://github.com/dornech/equities-classifier/commit/1626007cd78d726feb8a55ade4380eebd220a894))

### Build system

- **deps**: Bump release-drafter/release-drafter from 7 to 7.6.0
 (['af881c3'](https://github.com/dornech/equities-classifier/commit/af881c324f5ef08a7945af8dbf2bd44d167ece76))
- **deps**: Bump sigstore/gh-action-sigstore-python from 3.4.0 to 3.5.0
 (['b1a7108'](https://github.com/dornech/equities-classifier/commit/b1a71083cab762c755eb799e608f415320617dfc))


## [v0.6.0](https://github.com/dornech/equities-classifier/releases/tag/v0.6.0)  (2026-08-12) 

### Features

- Matching and merging for SecurityProviderRecords incl. test cases
(['fde59a1'](https://github.com/dornech/equities-classifier/commit/fde59a130900c04566a22a1ddaa5f1d66b46db2b))
- Template improvements - reorganize/group tests, dependency check in pre-commit
(['199fbbe'](https://github.com/dornech/equities-classifier/commit/199fbbee44acdf968e0f0470aff3fc10346d4a16))

### Bug fixes

- Switch from undetected-chromedriver to undetected, add missing dependency lxml
(['6eb361d'](https://github.com/dornech/equities-classifier/commit/6eb361d8ab08e930e6d2936ad318f82634796dbd))


## [v0.5.1](https://github.com/dornech/equities-classifier/releases/tag/v0.5.1)  (2026-08-09) 

### Features

- MotleyFool client with dynamic determination "Next-Action" code, alignment error handling of of clients
(['ec708c8'](https://github.com/dornech/equities-classifier/commit/ec708c8f504aa487b57d9d200ea066d7182ffcac))

### Bug fixes

- Updated pyproject.toml regarding dependencies
(['a15743f'](https://github.com/dornech/equities-classifier/commit/a15743f704e52d1f27bf45946d6529d70e0ec099))
- Missing docstrings
(['4e51f30'](https://github.com/dornech/equities-classifier/commit/4e51f30311e74c3697f3964b4d27e187b01dabf5))
- Small corrections for alignment error handling, mypy-fixes, other smaller fixes and clean-ups
(['96a1cfe'](https://github.com/dornech/equities-classifier/commit/96a1cfe02d0879be96b1543c76a5192d9616b6db))
- Optimize GitHub actions resource usage, avoid especially very expensive macOS-actions
(['0910fee'](https://github.com/dornech/equities-classifier/commit/0910fee0ed47b5cc6c377ee250ae79b8a7ba0204))


## [v0.5.0](https://github.com/dornech/equities-classifier/releases/tag/v0.5.0)  (2026-08-06) 

### Features

- MotleyFool client (for classification) including test cases
(['06fa443'](https://github.com/dornech/equities-classifier/commit/06fa443fdb9d41365abbf348fdb401f5b6c7dd55))

### Bug fixes

- Improvement OpenFIGI ans Morningstar clients and test further ruff fixes
(['e371d7f'](https://github.com/dornech/equities-classifier/commit/e371d7fe3a872bfe35a78d5ac2e3f0465b8476ef))
- Various fixes to overcome GitHub lint issues and clean ups
(['8df8fea'](https://github.com/dornech/equities-classifier/commit/8df8fead70db1b42ce9b63363748e43bb9d58314))


## [v0.4.1](https://github.com/dornech/equities-classifier/releases/tag/v0.4.1)  (2026-08-05) 

### Bug fixes

- Cleanup and regression test openfigi
(['c6abfdd'](https://github.com/dornech/equities-classifier/commit/c6abfdd8f49d395956ed436c7427a21858e1a236))
- Tests and fixes for Morningstar client
(['d00ade4'](https://github.com/dornech/equities-classifier/commit/d00ade4421b8740e9fb5a8835fd939e324a5b646))
- Ruff errors in Morningstar client
(['34f9e37'](https://github.com/dornech/equities-classifier/commit/34f9e37d38008add042c40378c1b3c9d4ab43e0b))


## [v0.4.0](https://github.com/dornech/equities-classifier/releases/tag/v0.4.0)  (2026-08-05) 

### Features

- Morningstar connector 3rd try with Selenium / undetected-chromedriver
(['3f4ebe1'](https://github.com/dornech/equities-classifier/commit/3f4ebe17e4b7a79e1978916cf05c97a64f6d9556))
- Morningstar connector 2nd try with anti-bot detection
(['46f925e'](https://github.com/dornech/equities-classifier/commit/46f925edadff70e4684261dedccb1b999b5ee894))
- Morningstar connector 2nd try
(['8f5f34f'](https://github.com/dornech/equities-classifier/commit/8f5f34ff3df2439834173ebfead3ab8447ae49e9))
- Morningstar connector 1st try
(['c09173e'](https://github.com/dornech/equities-classifier/commit/c09173e3aff61ad1d8ca8623e7030d44ca9c9fbf))

### Bug fixes

- Morningstar connector (better call it client) improvements and testcases
(['a78f02f'](https://github.com/dornech/equities-classifier/commit/a78f02fa1c9a64343488c2bb237337aff839088d))

### Chores

- Clean up data model, delete resolver/connector
(['2539243'](https://github.com/dornech/equities-classifier/commit/25392438214484c44df077f1e4bda87d4fe0a906))
- Archive latest changes resolver/connector before deleting
(['74015ff'](https://github.com/dornech/equities-classifier/commit/74015ff6d44d5d80fd67b5b2d1b93a99d071da89))


## [v0.3.2](https://github.com/dornech/equities-classifier/releases/tag/v0.3.2)  (2026-08-01) 

### Bug fixes

- OpenFIGI client - testcase with http-request and corrections
(['d6bab53'](https://github.com/dornech/equities-classifier/commit/d6bab532eeb5061627721b6592bf0dbb6b12a267))


## [v0.3.1](https://github.com/dornech/equities-classifier/releases/tag/v0.3.1)  (2026-08-01) 

### Bug fixes

- OpenFIGI client - testcases and corrections
(['2996b57'](https://github.com/dornech/equities-classifier/commit/2996b57479fa210cb51b31e3c9207aab6252d1b3))
- OpenFIGI client - use SHARE_CLASS_FIGI instead FIGI
(['57ea785'](https://github.com/dornech/equities-classifier/commit/57ea785b2f43414d26463fd45a7857c2b016219f))


## [v0.3.0](https://github.com/dornech/equities-classifier/releases/tag/v0.3.0)  (2026-08-01) 

### Features

- OpenFIGI client
(['f2fb32f'](https://github.com/dornech/equities-classifier/commit/f2fb32fe8198c236db12003ddd4d1a8c796c0a28))


## [v0.2.0](https://github.com/dornech/equities-classifier/releases/tag/v0.2.0)  (2026-07-30) 

### Features

- Add abstract resolver and connector interfaces
(['e93b9c3'](https://github.com/dornech/equities-classifier/commit/e93b9c36fb6e44417fb7aae6d29b3e2c0e55034a))


## [v0.1.0](https://github.com/dornech/equities-classifier/releases/tag/v0.1.0)  (2026-07-30) 

### Features

- Initial domain model
(['60fd9a1'](https://github.com/dornech/equities-classifier/commit/60fd9a149a133f5a0114a9e7168b51d4b3d672d7))
- Set up project based on ChatGPT input
(['f80409e'](https://github.com/dornech/equities-classifier/commit/f80409e3aa57f71ff71902dea4ca364607098102))

### Bug fixes

- Adjust pyproject.toml
(['ee723ab'](https://github.com/dornech/equities-classifier/commit/ee723ab428cf5f524a1acee2fd9496ab8846204a))
