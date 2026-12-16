# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/). Versions
follow [semantic versioning](https://semver.org/), the metapackage version is
updated according to the largest bump of any of the dependent packages.

% ADD NEW ENTRIES BELOW THIS COMMENT.

## 0.14.0 -- 2026-12-16

### Added

`mammos-ai`
: - Added interface methods for an inverse AI model that predicts intrinsic parameters Ms, A, and K1 from Hc, Mr, and BHmax. ([PR47](https://github.com/MaMMoS-project/mammos-ai/pull/47))
  - Added symbolic regression model `cube50_singlegrain_symbolic_regression_v1.0`. ([PR55](https://github.com/MaMMoS-project/mammos-ai/pull/55))

`mammos-analysis`
: - Refactor BHmax calculation to use B = μ₀(H + M) internally and support 4th-quadrant hysteresis loops. ([PR65](https://github.com/MaMMoS-project/mammos-analysis/pull/65))

`mammos-entity`
: - HTML representation for EntityCollection with support for collapsing nested collections. The HTML representation of Entity has been reworked to better align with the collection representation. ([PR232](https://github.com/MaMMoS-project/mammos-entity/pull/232))
  - Re-introduce slicing of `Entity` objects. `Entity.__getitem__` delegates to the underlying Quantity and returns a new `Entity` preserving ontology label, unit, and description. ([PR243](https://github.com/MaMMoS-project/mammos-entity/pull/243))
  - Tab-completion for dict-like access of elements in an EntityCollection in ipython/Jupyter notebooks. ([PR253](https://github.com/MaMMoS-project/mammos-entity/pull/253))

`tommos-adapter`: First version of the Ubermag adapter for the micromagnetic simulation package tommos.
: - Two drivers are avilable: `HysteresisDriver` for running hysteresis loops and `MinDriver` for energy minimization with or without an external field.
  - The function `create_mesh` can be used to create a mesh via `tommos mesh`. Alternatively, `read_mesh` can be used to read externally defined meshes.
  - The function `set_magnetization` can be used to set the initial values of the magnetization.
  - `TommosRunner` is the external runner defining the `tommos` command to run.
  - Plugins for `micromagneticdata` for reading simulation results.
  - `visualization` module for high-level functions plotting meshes, magnetization fields, and hysteresis loops.
  - Jupyter notebooks for quickstart, multigrain tutorial, and mesh generation.

### Changed

`mammos-ai`
: - Impose the beyond Stoner-Wohlfarth fixed-angle subpackage to use the entity `MagnetocrystallineAnisotropyConstantK1` and the letter `K1` instead of `Ku` and `K` as much as possible. Entities `UniaxialAnisotropyConstant` (`Ku`) are allowed but converted to `K1` internally. ([PR49](https://github.com/MaMMoS-project/mammos-ai/pull/49))

`mammos-analysis`
: - Changed `kuzmin_formula` to return a `SpontaneousMagnetization` entity and reject non-scalar `Ms_0`, `T_c`, and `s` inputs. ([PR105](https://github.com/MaMMoS-project/mammos-analysis/pull/105))
  - Classes `ExtrinsicProperties`, `MaximumEnergyProductProperties` and `LinearSegmentProperties` in the `hysteresis` module are now EntityCollection subclasses, so they can be converted to pandas dataframes and stored in the mammos-entity file formats. ([PR121](https://github.com/MaMMoS-project/mammos-analysis/pull/121))
  - Removed dependency of `KuzminResult` object from pydantic. Therefore input validation is manually run at initialization and the `pydantic` dependency of the package is removed. ([PR123](https://github.com/MaMMoS-project/mammos-analysis/pull/123))

`mammos-dft`
: - The `MicromagneticProperties` class is now a subclass of `mammos_entity.EntityCollection` and not a Pydantic `dataclass` anymore. Therefore the `pydantic` dependency was removed. ([PR76](https://github.com/MaMMoS-project/mammos-dft/pull/76))

`mammos-entity`
: - The name `description` is now allowed as key for an entity-like in an EntityCollection. ([PR235](https://github.com/MaMMoS-project/mammos-entity/pull/235))
  - The `description` argument in the creation of an `Entity` must be a keyword argument when initializing an `Entity`. ([PR257](https://github.com/MaMMoS-project/mammos-entity/pull/257))
  - Removed entity factory of short-hand functions. ([PR270](https://github.com/MaMMoS-project/mammos-entity/pull/270))
  - Updated packaged ontology to MagMO 0.0.6 (https://w3id.org/emmo/domain/magnetic-materials/0.0.6/inferred). ([PR280](https://github.com/MaMMoS-project/mammos-entity/pull/280))
  - `EntityCollection` HTML output now contains a plain-text fallback, so notebook viewers that drop stylesheets, such as GitHub, show the collection as text instead of unstyled markup. ([PR292](https://github.com/MaMMoS-project/mammos-entity/pull/292))
  - The mammos files now contain a new metadata, `ontology`, specifying the IRI and version of the used ontology to generate the files. For yaml and hdf5 files, keys `ontology_label` and `ontology_iri` have been renamed to `label` and `iri`, respectively. All metadata lines in csv files are now commented with the `#` symbol. ([PR295](https://github.com/MaMMoS-project/mammos-entity/pull/295))

`mammos-spindynamics`
: - The `MagnetizationData` class is now a subclass of `mammos_entity.EntityCollection` and not a Pydantic `dataclass` anymore. Therefore the `pydantic` dependency was removed. ([PR98](https://github.com/MaMMoS-project/mammos-spindynamics/pull/98))
  - The property `U_binder` for both `RunData` and `TemperatureSweepData` is now called `U_L` and it returns a `mammos_entity.Entity` object with label `BinderCumulant`. ([PR110](https://github.com/MaMMoS-project/mammos-spindynamics/pull/110))

### Removed

The package `mammos-mumag` has been removed from the `mammos` metapackage dependency list. It is superseeded by `tommos` + `tommos_adapter`.

### Fixed

`mammos-analysis`
: - Fixed logic of extracting hysteresis extrinsic properties if magnetization is flat zero. ([PR145](https://github.com/MaMMoS-project/mammos-analysis/pull/145))

`mammos-entity`
: - Fixed logic of the function `mammos_entity.search_labels`. Now it is possible to run `search_labels("")` to get all possible the ontology labels. ([PR224](https://github.com/MaMMoS-project/mammos-entity/pull/224))
  - Fixed `EntityCollection.metadata()` returning an empty dictionary for nested `EntityCollection` entries; metadata of nested collections is now resolved recursively. ([PR286](https://github.com/MaMMoS-project/mammos-entity/pull/286))

### Misc

`mammos-entity`
:  - Extended the HDF5 API documentation with a description of the HDF5 file structure and the interpretation rules for groups and datasets. ([PR242](https://github.com/MaMMoS-project/mammos-entity/pull/242))
  - Ontology queries during Entity creation are now cached to speed up repeated creation of the same entity. ([PR250](https://github.com/MaMMoS-project/mammos-entity/pull/250))
  - The shipped ontology is now in `xml` format in order to speed up loading. ([PR303](https://github.com/MaMMoS-project/mammos-entity/pull/303))

## 0.13.0 -- 2026-04-22

### Added

`mammos-analysis`
: - Added `mammos_analysis.demag.demag_cuboid` to provide a function for calculating
    the demagnetizing factors of a rectangular prism. ([PR70](https://github.com/MaMMoS-project/mammos-analysis/pull/70))

### Changed
`mammos-entity`
: - Updated versions of shipped ontologies: Magnetic Materials domain Ontology (MagMO) to 0.0.5. ([PR215](https://github.com/MaMMoS-project/mammos-entity/pull/215))

## 0.12.1 -- 2026-03-10

### Changed

`mammos-analysis`
: - Change in the signature of `KuzminResult.plot` function: it does not accept
    a `matplotlib.axes.Axes` object to plot the Kuzmin plots any more.
    ([PR82](https://github.com/MaMMoS-project/mammos-analysis/pull/82))
  - Store spontaneous magnetisation in kA/m in `KuzminResult`.
    ([PR83](https://github.com/MaMMoS-project/mammos-analysis/pull/83))

## 0.12.0 -- 2026-03-06

### Added

`mammos-dft`
: - Added material Y2Ti4Fe18 to database. ([PR56](https://github.com/MaMMoS-project/mammos-dft/pull/56))

`mammos-entity`
: - Now `Entity` instances have a `description` attribute, containing a
    string with user-defined information (empty by default). ([PR102](https://github.com/MaMMoS-project/mammos-entity/pull/102))
  - `EntityCollection` instances have a `description` attribute, containing
    a string with user-defined information (empty by default). ([PR103](https://github.com/MaMMoS-project/mammos-entity/pull/103))
  - Added i/o functionalities to preserve `description` attribute for
    `Entity` and `EntityCollection` instances. This results in an extra
    metadata line (in csv format v3) or key (in yaml format v2) for files.
    Furthermore, in csv format v3 ontology and unit information are no longer
    commented. ([PR105](https://github.com/MaMMoS-project/mammos-entity/pull/105))
  - Added function `mammos_entity.search_labels` to search for matches in the
    ontology to a specific label. ([PR117](https://github.com/MaMMoS-project/mammos-entity/pull/117))
  - New methods `EntityCollection.metadata` to extract metadata for all
    entities in a collection (as dictionary) and
    `EntityCollection.from_dataframe` to convert a `pandas.DataFrame` +
    metadata dictionary into an `EntityCollection`. ([PR123](https://github.com/MaMMoS-project/mammos-entity/pull/123))
  - Dictionary-like interface for `EntityCollection`: support for element
    access with `["name"]` notation, iterating over entities in collection and
    member-checks with `in`. ([PR130](https://github.com/MaMMoS-project/mammos-entity/pull/130))
  - Added functions to create anisotropy constants `mammos_entity.K1`,
    `mammos_entity.K2`. ([PR141](https://github.com/MaMMoS-project/mammos-entity/pull/141))
  - Support for reading and writing HDF5 files. ([PR147](https://github.com/MaMMoS-project/mammos-entity/pull/147))
  - A new property `Entity.ontology_iri` that returns the IRI of the
    corresponding element in the ontology. ([PR161](https://github.com/MaMMoS-project/mammos-entity/pull/161))
  - Mammos yaml v2: description is now a top-level key; non-entity elements in a
    collection no longer have keys with null values (ontology_label,
    ontology_iri, descripiton, [unit]) in the yaml representation. ([PR173](https://github.com/MaMMoS-project/mammos-entity/pull/173))
  - Mammos yaml v2: support for nested entity collections. ([PR174](https://github.com/MaMMoS-project/mammos-entity/pull/174))
  - Mammos yaml v2: empty entity collections can not be saved to yaml (empty
    nested collections are allowed). ([PR176](https://github.com/MaMMoS-project/mammos-entity/pull/176))

### Changed

`mammos-entity`
: - Class `EntityCollection` can now be accessed with
    `mammos_entity.EntityCollection`. Operations are moved into the
    `mammos_entity.operations` submodules and are no longer accessible from
    the `mammos_entity` namespace. (Internally, some private submodules were
    renamed: `_base` -> `_entity`, `_entities` -> `_factory`, and
    `_onto` -> `_ontology`. The code for `EntityCollection` has been moved
    to `mammos_entity._entity_collection`.) ([PR115](https://github.com/MaMMoS-project/mammos-entity/pull/115))
  - The method `to_dataframe` of class `EntityCollection` now has default
    value `include_units=False`. ([PR116](https://github.com/MaMMoS-project/mammos-entity/pull/116))
  - Definition and methods of `Entity` now rely on a list of set
    equivalencies, called `mammos_equivalencies`. For the moment, they only
    include equivalencies between different temperature units. ([PR118](https://github.com/MaMMoS-project/mammos-entity/pull/118))
  - The API for writing and reading files has been changed in a backward
    incompatible way. Writing is now done via methods
    `EntityCollection.to_csv`, `EntityCollection.to_hdf5` and
    `EntityCollection.to_yaml`. Reading with the functions
    `mammos_entity.from_csv`, `mammos_entity.from_hdf5`, and
    `mammos_entity.from_yaml`. The `io` submodule has been removed. ([PR154](https://github.com/MaMMoS-project/mammos-entity/pull/154))
  - Saving an empty EntityCollection to csv is no longer allowed. ([PR160](https://github.com/MaMMoS-project/mammos-entity/pull/160))
  - All elements in an EntityCollection must have names of type str. ([PR172](https://github.com/MaMMoS-project/mammos-entity/pull/172))
  - Updated versions of shipped ontologies: Magnetic Materials domain Ontology
    (MagMO) to 0.0.4, EMMO to 1.0.3. ([PR177](https://github.com/MaMMoS-project/mammos-entity/pull/177))

`mammos-spindynamics`
: - Changed unit for spontaneous magnetization entities from `A/m` to
    `kA/m`. ([PR68](https://github.com/MaMMoS-project/mammos-spindynamics/pull/68))

### Removed

`mammos-dft`
: - Material Nd2Fe14B has been removed from the database. ([PR49](https://github.com/MaMMoS-project/mammos-dft/pull/49))

`mammos-mumag`
: - Removed material parameter `K2`, unused in the micromagnetic simulation.
    ([PR114](https://github.com/MaMMoS-project/mammos-mumag/pull/114))

`mammos-spindynamics`
: - Material Nd2Fe14B has been removed from the database. ([PR14](https://github.com/MaMMoS-project/mammos-spindynamics/pull/14))

### Fixed

`mammos-analysis`
: - Changed `SpontaneousMagnetization` to `Magnetization` where relevant.
    Changed `Ms` to `M` where relevant. ([PR69](https://github.com/MaMMoS-project/mammos-analysis/pull/69))

`mammos-entity`
: - Conversion to dataframe failed for entity collections containing only scalar
    entities. ([PR157](https://github.com/MaMMoS-project/mammos-entity/pull/157))
  - Conversion of nested entity collection to dataframe is now prohibited.
    Before, the elements of the inner collection were added as dataframe rows.
    ([PR158](https://github.com/MaMMoS-project/mammos-entity/pull/158))
  - Fixed unit definition logic after update to MagMO 0.0.4. If the user
    provides a unit, it is accepted if it is equivalent to any of the ontology
    defined units. ([PR169](https://github.com/MaMMoS-project/mammos-entity/pull/169))
  - Creating entities with secondary labels will from now on produce entities
    with the `prefLabel` as their `ontology_label`. ([PR170](https://github.com/MaMMoS-project/mammos-entity/pull/170))

`mammos-mumag`
: - Changed `SpontaneousMagnetization` to `Magnetization` when relevant.
    ([PR121](https://github.com/MaMMoS-project/mammos-mumag/pull/121))
  - Fixed logic of downloading meshes from Zenodo: if HTTP return code is not
    200 (everything OK), fallback on Keeper and download mesh from there.
    ([PR103](https://github.com/MaMMoS-project/mammos-mumag/pull/103))
  - Fixed and better documented mesh initialization logic. First meshes are
    searched locally, interpreting the mesh name as its path. If they are not
    found, the mesh name is looked up in the Zenodo record. ([PR106](https://github.com/MaMMoS-project/mammos-mumag/pull/106))
  - Fixed bug in code, where parameters `size` and `scale` were not actually
    read. ([PR113](https://github.com/MaMMoS-project/mammos-mumag/pull/113))
  - Fixed typo in documentation. ([PR128](https://github.com/MaMMoS-project/mammos-mumag/pull/128))

### Misc

`mammos-dft`
: - Added source in the database of all calculations. ([PR46](https://github.com/MaMMoS-project/mammos-dft/pull/46))

`mammos-entity`
: - Use of `csv` Python module for i/o in csv format. ([PR104](https://github.com/MaMMoS-project/mammos-entity/pull/104))
  - IRI is not checked for consistency when reading a file anymore. ([PR187](https://github.com/MaMMoS-project/mammos-entity/pull/187))
  - Changed selection process of ontology label in the initialization of an
    Entity. First, the given label is matched for `prefLabel` in the ontology.
    If no match is found, the given label is matched for all alternative labels.
    If any of the previous steps finds more than one match, an error is raised.
    If no matches are found after the previous steps, an error is raised.
    ([PR191](https://github.com/MaMMoS-project/mammos-entity/pull/191))
  - An internal helper function to convert an entity-like to the desired entity.
    ([PR201](https://github.com/MaMMoS-project/mammos-entity/pull/201))

`mammos-mumag`
: - Removed debugging messages generated in the conjugate gradient optimization
    during the hysteresis loop. ([PR118](https://github.com/MaMMoS-project/mammos-mumag/pull/118))

## 0.11.2 -- 2025-12-22

### Added

`mammos-analysis`
: - `extract_BHmax`: calculate BHmax based on M, H and demagnization_coefficient. This replaces `extract_maximum_energy_product()` which has the same purpose but a different user interface. ([PR53](https://github.com/MaMMoS-project/mammos-analysis/pull/53))

### Removed

`mammos-anylis`
: - `extract_maximum_energy_product()`. Use `extract_BHmax` instead. ([PR53](https://github.com/MaMMoS-project/mammos-analysis/pull/53))

### Misc

`mammos`
: - Updated hard magnetic AI surrogate model notebook ([PR65](https://github.com/MaMMoS-project/mammos/pull/65)), after upgrade of [mammos-analysis to version 0.4.0](https://github.com/MaMMoS-project/mammos-analysis/tree/0.4.0)

## 0.11.1 -- 2025-12-18

### Added

`mammos`
: - Added micromagnetic simulation data to hard magnet AI example (and scripts to compute the data)
    ([PR62](https://github.com/MaMMoS-project/mammos/pull/62), [PR63](https://github.com/MaMMoS-project/mammos/pull/63))

### Fixed

`mammos`
: - Set the available number of `OMP_NUM_THREADS` to 1 in the spindynamics notebook. ([PR58](https://github.com/MaMMoS-project/mammos/pull/58))
  - Fixed binder links to AI spindynamics notebooks. ([PR59](https://github.com/MaMMoS-project/mammos/pull/59))

`mammos-spindynamics`
: - Indexing of `TemperatureSweepData` sub-runs. ([PR54](https://github.com/MaMMoS-project/mammos-spindynamics/pull/54))

## 0.11.0 -- 2025-12-17

### Added

`mammos`
: - New demonstrator notebook: performing spindynamics simulations with UppASD
    to get temperature-dependent intrinsic properties.
    ([PR55](https://github.com/MaMMoS-project/mammos/pull/55))

`mammos-analysis`
: - Initial guesses for the Kuz'min fit are now allowed.
    ([PR50](https://github.com/MaMMoS-project/mammos-analysis/pull/50))

`mammos-spindynamics`
: - Python interface for UppASD.
    ([PR42](https://github.com/MaMMoS-project/mammos-spindynamics/pull/42),
    [PR43](https://github.com/MaMMoS-project/mammos-spindynamics/pull/43))

### Changed

`mammos`
: - Hard magnet demonstrator notebooks now use `Fe2.33Ta0.67Y` as default
    material. ([PR49](https://github.com/MaMMoS-project/mammos/pull/49))

`mammos-analysis`
: - Improved heuristics for the initial guess for the Kuz'min fit to make the
    fitting more robust. ([PR50](https://github.com/MaMMoS-project/mammos-analysis/pull/50))

`mammos-dft`
: - The values of posfiletype and maptype were added to the databases.
    ([PR43](https://github.com/MaMMoS-project/mammos-dft/pull/43))

## 0.10.0 -- 2025-12-15

### Added

`mammos-dft`
: - A new function {py:func}`mammos_dft.db.get_uppasd_properties` to get inputs required for UppASD from the database. ([PR41](https://github.com/MaMMoS-project/mammos-dft/pull/41))

## 0.9.1 -- 2025-12-12

### Fixed

`mammos-entity`
: - Fixed logic to establish ontology-preferred units. ([PR98](https://github.com/MaMMoS-project/mammos-entity/pull/98))

`mammos-spindynamics`
: - Fixed header of `M.csv` for Fe3Y and Fe2.33Ta0.67Y. ([PR45](https://github.com/MaMMoS-project/mammos-spindynamics/pull/45))

## 0.9.0 -- 2025-12-11

New package `mammos-ai` added.

### Added

`mammos-ai`
: - A new AI model which can predict extrinsic magnetic properties (Hc, Mr, BHmax) from the
    intrinsic micromagnetic parameters Ms, A and K has been added. ([PR5](https://github.com/MaMMoS-project/mammos-ai/pull/5), [PR6](https://github.com/MaMMoS-project/mammos-ai/pull/6))

## 0.8.2 -- 2025-12-10

### Misc

`mammos`
: - Refactored Demonstrator page with examples from the `mammos` metapackage. ([PR46](https://github.com/MaMMoS-project/mammos/pull/46))

`mammos-dft`
: - Materials Fe3Y and Fe2.33Ta0.67Y were added to the database. ([PR39](https://github.com/MaMMoS-project/mammos-dft/pull/39))

`mammos-spindynamics`
: - Materials Fe3Y and Fe2.33Ta0.67Y were added to the database. ([PR41](https://github.com/MaMMoS-project/mammos-spindynamics/pull/41))

## 0.8.1 -- 2025-12-03

### Misc

`mammos-mumag`
: - Fixed dependencies: added `matplotlib`, `pandas`, and `urllib3`. ([PR93](https://github.com/MaMMoS-project/mammos-mumag/pull/93))

`mammos-spindynamics`
: - Fixed dependencies: added `numpy`. ([PR38](https://github.com/MaMMoS-project/mammos-spindynamics/pull/38))

## 0.8.0 -- 2025-11-27

### Added

`mammos-analysis`
: - Added `celsius=True` option in the `plot` methods for the {py:mod}`mammos_analysis.kuzmin` module to generate plots in degree Celsius. ([PR40](https://github.com/MaMMoS-project/mammos-analysis/pull/40))

`mammos-mumag`
: - Added `tesla=True` option in the `plot` method of {py:class}`mammos_mumag.hysteresis.Result` to generate the hysteresis loop in Tesla units. ([PR87](https://github.com/MaMMoS-project/mammos-mumag/pull/87))

### Changed

`mammos_entity`
: - Improved `io` notebook. Use cases for working with {py:class}`~mammos_entity.EntityCollection` objects are added. ([PR83](https://github.com/MaMMoS-project/mammos-entity/pull/83))

### Misc

`mammos-entity`
: - Fix dependencies: remove upper limit for `emmontopy` and add `pandas>2`. ([PR93](https://github.com/MaMMoS-project/mammos-entity/pull/93))

## 0.7.0 -- 2025-11-05

### Added

`mammos-mumag`
: - Two new notebooks {doc}`/examples/mammos-mumag/hysteresis` and
    {doc}`/examples/mammos-mumag/additional-functionality` documenting
    additional functionality of `mammos-mumag`. ([PR42](https://github.com/MaMMoS-project/mammos-mumag/pull/42))
  - Create cli command `unv2fly` to convert unv mesh to fly format. ([PR61](https://github.com/MaMMoS-project/mammos-mumag/pull/61))
  - Added notebook {doc}`/examples/mammos-mumag/using_tesla` for information on how to set up a workflow in Tesla. ([PR68](https://github.com/MaMMoS-project/mammos-mumag/pull/68))
  - Added possibility to install GPU support (both CUDA and ROCm) with `pip` via the extra dependencies. ([PR81](https://github.com/MaMMoS-project/mammos-mumag/pull/81))

### Fixed

`mammos-analysis`
: - The function {py:func}`mammos_analysis.kuzmin.kuzmin_properties` will not assume the magnetization input is in `A/m`. If the input is in a unit not convertible to `A/m` (e.g., Tesla), an error is raised. ([PR31](https://github.com/MaMMoS-project/mammos-analysis/pull/31))

`mammos-mumag`
: - Fixed default `outdir` input in two functions in {py:mod}`mammos_mumag.simulation`. ([PR69](https://github.com/MaMMoS-project/mammos-mumag/pull/69))

### Changed

`mammos-mumag`
: - Now {py:func}`mammos_mumag.hysteresis.run` can be used to execute simulations with multigrain materials. ([PR46](https://github.com/MaMMoS-project/mammos-mumag/pull/46))
  - Implement automatic retries to download meshes if the requests fail. The requests will try three times in total, with a backoff factor of 0.1. ([PR70](https://github.com/MaMMoS-project/mammos-mumag/pull/70))
  - Documentation is updated. Parameters have been formatted to snake case when possible. The names `h_start`, `h_final`, `h_step`, `n_h_steps`, `m_step`, `m_final`, and `tol_h_mag_factor` take the place of `hstart`, `hfinal`, `hstep`, `nhsteps`, `mstep`, `mfinal`, and `tol_hmag_factor`. Whenever possible, reasonable entities have been defined. The unused variables `iter_max`, `tol_u`, and `verbose` have been removed. **Warning**: this PR causes failure in previously defined workflows if the variables were defined by the user. ([PR71](https://github.com/MaMMoS-project/mammos-mumag/pull/71))

### Misc

`mammos-mumag`
: - Added {doc}`examples/mammos-mumag/hysteresis` to document full functionality of {py:mod}`mammos_mumag` when running a hysteresis loop simulation. Additionally, show the functionality of the package irrelevant to an average user in {doc}`examples/mammos-mumag/additional-functionality`. ([PR42](https://github.com/MaMMoS-project/mammos-mumag/pull/42))

## 0.6.0 -- 2025-08-13

### Added

`mammos-entity`
: - CSV files written with `mammos_entity.io` can now optionally contain
    a description. ([PR52](https://github.com/MaMMoS-project/mammos-entity/pull/52))
  - Support for YAML as additional file format in `mammos_entity.io`.
    ([PR59](https://github.com/MaMMoS-project/mammos-entity/pull/59), [PR69](https://github.com/MaMMoS-project/mammos-entity/pull/69), [PR70](https://github.com/MaMMoS-project/mammos-entity/pull/70))
  - Two new functions `mammos_entity.io.entities_to_file` and
    `mammos_entity.io.entities_from_file` to write and read entity
    files. The file type is inferred from the file extension. ([PR57](https://github.com/MaMMoS-project/mammos-entity/pull/57))
  - A function {py:func}`mammos_entity.operations.concat_flat` to concatenate compatible
    entities, quantities and array-likes into a single entity. ([PR56](https://github.com/MaMMoS-project/mammos-entity/pull/56))

`mammos-mumag`
: - Add function {py:func}`mammos_mumag.hysteresis.read_result` to read the
    result of a hysteresis loop from a folder (without running the hysteresis
    calculation again). ([PR48](https://github.com/MaMMoS-project/mammos-mumag/pull/48))
  - Implement {py:class}`mammos_mumag.mesh.Mesh` class that can read and display
    information of local meshes, meshes on Zenodo and meshes given by the user.
    ([PR53](https://github.com/MaMMoS-project/mammos-mumag/pull/53))

### Changed

`mammos-analysis`
: - The Kuz'min formula to evaluate micromagnetic properties can now accept
    Curie Temperature Tc and spontaneous magnetisation at zero temperature Ms_0
    as optional inputs. If given, they are not optimised by fitting the
    magnetisation curve. ([PR12](https://github.com/MaMMoS-project/mammos-analysis/pull/12))
  - The initial guess for the optimization of the Curie Temperature in Kuz'min
    formula is set to a much lower temperature (depending on the data). ([PR18](https://github.com/MaMMoS-project/mammos-analysis/pull/18))

`mammos-entity`
: - When reading files with `mammos_entity.io` IRIs are now checked in
    addition to ontology labels and file reading fails if there is a mismatch
    between IRI and ontology label. ([PR68](https://github.com/MaMMoS-project/mammos-entity/pull/68))

`mammos-mumag`
: - Changed the output of the hysteresis loop in compliance with
    `mammos_entity.io` v2. ([PR54](https://github.com/MaMMoS-project/mammos-mumag/pull/54))

### Deprecated

`mammos-entity`
: - The functions `mammos.entity.io.entities_to_csv` and
    `mammos_entity.io.entities_from_csv` have been deprecated. Use
    `mammos_entity.io.entities_to_file` and
    `mammos_entity.io.entities_from_file` instead. ([PR58](https://github.com/MaMMoS-project/mammos-entity/pull/58))

### Fixed

`mammos-entity`
: - On Windows, CSV files written with mammos-entity had blank lines between all
    data lines. ([PR66](https://github.com/MaMMoS-project/mammos-entity/pull/66))
  - Writing CSV files with entities of different shapes 0 and 1, where elements
    with shape 0 were broadcasted is no longer supported as it is not round-trip
    safe. ([PR67](https://github.com/MaMMoS-project/mammos-entity/pull/67))

`mammos-dft`
: - Update attribute name of uniaxial anisotropy constant to `Ku_0` from `K1_0`
    for the returned `MicromagneticProperties` object during a database lookup.
    ([PR19](https://github.com/MaMMoS-project/mammos-dft/pull/19))

`mammos-mumag`
: - Fixed the default values of the
    {py:class}`~mammos_mumag.materials.MaterialDomain` class. ([PR41](https://github.com/MaMMoS-project/mammos-mumag/pull/41))

## 0.5.0 -- 2025-07-11

### Added

`mammos-entity`
: - A new submodule `mammos_entity.io` that provides two functions to
    write and read CSV files with additional ontology metadata. For more details
    refer to the new `io` documentation.
    ([PR29](https://github.com/MaMMoS-project/mammos-entity/pull/29), [PR46](https://github.com/MaMMoS-project/mammos-entity/pull/46), [PR47](https://github.com/MaMMoS-project/mammos-entity/pull/47) )

### Fixed

`mammos-entity`
: - Fix bug when defining unitless entities. ([PR37](https://github.com/MaMMoS-project/mammos-entity/pull/37) and [PR45](https://github.com/MaMMoS-project/mammos-entity/pull/45))

## 0.4.0 -- 2025-06-27

### Changed

`mammos-entity`
: - The `Entity` class is no longer a subclass of `mammos_units.Quantity`.
    As a consequence it does no longer support mathematical operations. Use the
    attribute `.quantity` (or the short-hand `.q`) to access the underlying
    quantity and to perform (mathematical) operations. ([PR28](https://github.com/MaMMoS-project/mammos-entity/pull/28))
  - The package now comes with a bundled ontology consisting of [EMMO](https://github.com/emmo-repo/EMMO) (version 1.0.0-rc3) and [Magnetic
    Material](https://github.com/MaMMoS-project/MagneticMaterialsOntology)
    (version 0.0.3). Internet access is no longer required. ([PR33](https://github.com/MaMMoS-project/mammos-entity/pull/33))

`mammos`
: - Use Fe16N2 instead of Nd2Fe14B in hard magnet workflow. ([PR17](https://github.com/MaMMoS-project/mammos/pull/17))

## 0.3.0 -- 2025-06-11

### Added

`mammos-entity`
: - New predefined entity `mammos_entity.J`
  - New predefined entity `mammos_entity.Js`

`mammos-mumag`
: - Optional argument `plotter` in `plot_configuration` to add a vector plot
    of a magnetization configuration to a {py:class}`pyvista.Plotter` provided
    by the caller.

### Changed

`mammos-entity`
: - Return a `mammos_units.UnitConversionError` (inherited from
    `astropy.units`) when trying initialize an entity with incompatible units.

## 0.2.0 -- 2025-06-06

### Added

`mammos`
: - Command-line script `mammos-fetch-examples` to download all example
    notebooks.

`mammos-entity`
: - Entity objects have `ontology_label_with_iri` attribute.

### Changed

`mammos-entity`
: - When trying to initialize an entity with a wrong unit the error message does
    now show the required unit defined in the ontology.

### Fixed

`mammos-entity`
: - `Entity.to` did not return a new entity in the requested units and instead
    used the default entity units.
  - `Entity.axis_label`: unit inside parentheses instead of brackets.

## 0.1.0 -- 2025-06-05

### Added

`mammos` -- 0.1.0
: - Workflows for hard magnets and sensor shape optimization.
  - Ensures compatible software components are installed.

`mammos-analysis` -- 0.1.0
: - Calculation of macroscopic properties (Mr, Hc, BHmax) from a hysteresis
    loop.
  - Fitting of the linear segment of a hysteresis loop.
  - Calculation of temperature-dependent micromagnetic properties from atomistic
    spin dynamics simulations using Kuz’min equations.

`mammos-dft` -- 0.3.0
: - Database lookup functionality for a selection of pre-computed materials.

`mammos-entity` -- 0.5.0
: - Provides entities: quantities with links to the MaMMoS ontology (based on
    EMMO) by combining `mammos-units` and [EMMOntoPy](https://github.com/emmo-repo/EMMOntoPy).
  - Helper functions to simplify creation of commonly required magnetic entities.

`mammos-mumag` -- 0.6.0
: - Finite-element hysteresis loop calculations.
  - Requires a separate installation of [esys-escript](https://github.com/LutzGross/esys-escript.github.io/).

`mammos-spindynamics` -- 0.2.0
: - Database lookup functionality for a selection of pre-computed materials.

`mammos-units` -- 0.3.1
: - Extension of astropy.units that allows working with quantities (units with
    values) containing additional units relevant for magnetism.
