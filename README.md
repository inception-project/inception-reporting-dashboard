# INCEpTION Reporting Dashboard

The INCEpTION Reporting Dashboard helps you track and visualize the progress of your INCEpTION project(s). It provides tools to monitor metrics, analyze annotations, and export progress reports.

## Features

- Visualize project metrics and annotation types.
- Export progress reports for centralized tracking.
- Browser-based interface for ease of use.

## Getting Started

1. **Check Python Version**: Ensure you have Python 3.11 or higher installed. You can verify this by running:

   ```bash
   python --version
   ```

2. **Install the Package**: Install the package using pip:

   ```bash
   pip install -U inception-reports
   ```

3. **Run the Application**:

   - To launch the dashboard, use:

     ```bash
     inception_reports
     ```

4. **Follow the Instructions**: The application will open a browser window. Follow the on-screen instructions to proceed.

## Notes on Customization

This package has been developed with [GeMTeX](https://www.medizininformatik-initiative.de/en/gemtex-automated-indexing-medical-texts-research) in mind, and certain configurations, such as `excluded_types.json` in the `inception_reports` home directory, are tailored to its requirements. Users are encouraged to adjust these configurations to suit the specific needs of their projects.


## Using the Docker Image

The dashboard is also available as a Docker image via GitHub Container Registry.

### Pull the Image

```bash
docker pull ghcr.io/inception-project/inception-reporting-dashboard:latest
````

Replace `latest` with a specific version (e.g. `0.9.7`) if needed.

### Run the Application

```bash
docker run --rm -p 8501:8501 \
  ghcr.io/inception-project/inception-reporting-dashboard:latest \
  --manager
```

The application will open in your browser at:

```
http://localhost:8501
```

### Notes

* Configuration files (e.g. `excluded_types.json`) can be mounted into the container using Docker volumes if customization is required.

## Issues and Contributions

This package is under active development. If you encounter any bugs or issues, please open a [GitHub issue](https://github.com/inception-project/inception-reporting-dashboard/issues).

We welcome contributions! For details on how to contribute, see our [Contributing Guidelines](CONTRIBUTORS.txt).

### Development Setup

The project uses [uv](https://docs.astral.sh/uv/). To set up a development environment and enable the Git hooks:

```bash
uv sync --all-groups
uv run pre-commit install
```

The pre-commit hooks check that the dashboard version in `inception_reports/dashboard_version.py` matches `pyproject.toml` (updating it if not; stage the updated file and commit again), and run the formatter and linter checks. You can also run the checks by hand:

```bash
uv run task code-quality  # all checks run on commit
uv run task lint          # ruff check
uv run task format-check  # ruff format --check
uv run task format        # apply ruff formatting
uv run task test          # pytest
uv run task typecheck     # pyright
```

### Release

Between releases, `main` carries a development version such as `1.2.2.dev0`. To make a release:

1. Start the **Prepare release** workflow (Actions → Prepare release → Run workflow) on the branch to release from, usually `main`. Enter the release version (e.g. `1.2.1`). The next development version defaults to the next patch version (e.g. `1.2.2.dev0`); enter a different one if the next release is not a patch release. Tick *Dry run* to check everything without pushing.
2. The workflow sets the release version in `pyproject.toml`, `uv.lock` and `inception_reports/dashboard_version.py`, runs the linter and tests, commits and tags `v1.2.1`, sets the next development version, commits, pushes, and starts the **Release** workflow on the tag.
3. The **Release** workflow checks that the tag matches the version in the files, runs the linter and tests, publishes to PyPI, creates the GitHub release with generated notes and pushes the Docker image. The `latest` image tag only moves if the release is the highest version.
4. Edit the generated release notes on GitHub if needed.

Pushing a `v*` tag by hand also starts the **Release** workflow. To rebuild the Docker image of an existing release, start the **Docker image** workflow on its tag.

## License

This project is licensed under the terms of the [LICENSE](LICENSE) file.
