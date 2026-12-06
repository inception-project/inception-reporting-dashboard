from streamlit.testing.v1 import AppTest

from inception_reports.charts import (
    build_annotation_breakdown_figure,
    build_documents_status_figure,
)
from inception_reports.models import ExportedProjectData


def _project_data() -> ExportedProjectData:
    return ExportedProjectData(
        project_name="project.alpha",
        project_tags=["tag1"],
        doc_categories={
            "NEW": 1,
            "ANNOTATION_IN_PROGRESS": 2,
            "ANNOTATION_FINISHED": 3,
            "CURATION_IN_PROGRESS": 4,
            "CURATION_FINISHED": 5,
        },
        doc_token_categories={
            "NEW": 10,
            "ANNOTATION_IN_PROGRESS": 20,
            "ANNOTATION_FINISHED": 30,
            "CURATION_IN_PROGRESS": 40,
            "CURATION_FINISHED": 50,
        },
        type_counts={},
        aggregation_mode="Sum",
        created="2024-01-01",
        inception_version="38.4",
        dashboard_version="0.9.7",
    )


def test_build_documents_status_figure_has_document_and_token_traces():
    figure = build_documents_status_figure(_project_data())

    assert len(figure.data) == 2
    assert figure.layout.updatemenus[0].buttons[0].label == "Documents"
    assert figure.layout.updatemenus[0].buttons[1].label == "Tokens"


def test_build_annotation_breakdown_figure_adds_feature_drilldown():
    figure = build_annotation_breakdown_figure(
        {
            "Concept": {
                "total": 3,
                "documents": {"doc1.txt": 3},
                "features": {
                    "disorder": {"doc1.txt": 2},
                    "finding": {"doc1.txt": 1},
                },
            }
        },
        show_only_curated=True,
    )

    assert len(figure.data) == 3
    assert figure.layout.title.text == "Types of Annotations (Curated Docs)"
    assert figure.layout.updatemenus[0].buttons[1].label == "Concept"


def test_renders_charts_of_projects_with_identical_statistics():
    def app():
        from dataclasses import replace

        from inception_reports.charts import render_project_charts
        from tests.test_charts import _project_data

        for index, name in enumerate(["project.alpha", "project.beta"]):
            project_data = replace(_project_data(), project_name=name)
            render_project_charts(
                project_data, {}, show_only_curated=True, key=f"project-{index}"
            )

    app_test = AppTest.from_function(app).run()

    assert not app_test.exception
    assert len(app_test.get("plotly_chart")) == 4
