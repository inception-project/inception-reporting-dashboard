---
name: Release
about: Create a new release of the reporting dashboard

---

**Checklist**

- [ ] Make sure all issues for the milestone are completed, otherwise move them
- [ ] Check that the build on the branch to release from (usually `main`) is green
- [ ] Run the **Prepare release** workflow on that branch with the release version (optionally first as a dry run)
- [ ] Wait for the **Release** workflow to publish to PyPI, create the GitHub release and push the Docker image (approve the `pypi` deployment if asked)
- [ ] Edit the generated release notes on GitHub based on the issues in the respective milestone
- [ ] Create a new milestone
