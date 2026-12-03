import pytest

from mat3ra.ide.tools.cluster import get_cluster_name

DEFAULT_CLUSTER_NAME = "cluster-001"
CLUSTERS_ENVIRONMENT_VARIABLE = "CLUSTERS"


@pytest.mark.parametrize(
    ("clusters", "arguments", "expected_name"),
    [
        ('["cluster-007", "cluster-008"]', {}, "cluster-007"),
        ("", {}, DEFAULT_CLUSTER_NAME),
        (None, {}, DEFAULT_CLUSTER_NAME),
        (None, {"name": "cluster-002"}, "cluster-002"),
    ],
)
def test_get_cluster_name(clusters, arguments, expected_name, monkeypatch):
    if clusters is None:
        monkeypatch.delenv(CLUSTERS_ENVIRONMENT_VARIABLE, raising=False)
    else:
        monkeypatch.setenv(CLUSTERS_ENVIRONMENT_VARIABLE, clusters)
    assert get_cluster_name(**arguments) == expected_name
