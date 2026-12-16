Downloading framework example notebooks
---------------------------------------

To conveniently download all example notebooks use the ``mammos-fetch-examples``
command-line tool, which is installed as part of the ``mammos`` package. All notebooks are
written to a new `examples` directory with a subdirectory per package. The
command fails if a directory or file with the name `examples` exists in the
current working directory.

Upon completion a list of downloaded examples is displayed:

.. code:: shell

   $ mammos-fetch-examples
   Downloading examples...
   The following examples have been downloaded:
   examples/mammos/hard-magnet-ai-surrogate-model.ipynb
   examples/mammos/hard-magnet-material-exploration.ipynb
   examples/mammos/hard-magnet-tutorial.ipynb
   examples/mammos/mammos-thinfilm-simulation.ipynb
   examples/mammos/sensor.ipynb
   examples/mammos/spindynamics-temperature-dependent-parameters.ipynb
   examples/mammos/tommos-energy-minimization.ipynb
   examples/mammos-analysis/quickstart.ipynb
   examples/mammos-dft/quickstart.ipynb
   examples/mammos-entity/quickstart.ipynb
   examples/mammos-entity/io.ipynb
   examples/mammos-spindynamics/quickstart.ipynb
   examples/mammos-units/example.ipynb
   examples/mammos-units/quickstart.ipynb
   examples/tommos-adapter/quickstart.ipynb
   examples/tommos-adapter/multigrain-tutorial.ipynb
   examples/tommos-adapter/meshes.ipynb
