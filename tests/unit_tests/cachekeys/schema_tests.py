# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.

import pytest
from marshmallow import ValidationError

from superset.cachekeys.schemas import CacheInvalidationRequestSchema, Datasource


def test_cache_invalidation_schema_with_uids() -> None:
    result = CacheInvalidationRequestSchema().load(
        {"datasource_uids": ["uid1", "uid2"]}
    )
    assert result["datasource_uids"] == ["uid1", "uid2"]


def test_cache_invalidation_schema_with_datasources() -> None:
    result = CacheInvalidationRequestSchema().load(
        {
            "datasources": [
                {
                    "database_name": "main",
                    "datasource_name": "my_table",
                    "schema": "public",
                    "datasource_type": "table",
                }
            ]
        }
    )
    assert len(result["datasources"]) == 1
    assert result["datasources"][0]["database_name"] == "main"
    assert result["datasources"][0]["datasource_type"] == "table"


def test_cache_invalidation_schema_with_both_fields() -> None:
    result = CacheInvalidationRequestSchema().load(
        {
            "datasource_uids": ["uid1"],
            "datasources": [
                {
                    "datasource_name": "t",
                    "datasource_type": "table",
                }
            ],
        }
    )
    assert result["datasource_uids"] == ["uid1"]
    assert len(result["datasources"]) == 1


def test_cache_invalidation_schema_empty() -> None:
    result = CacheInvalidationRequestSchema().load({})
    assert result == {}


def test_datasource_schema_valid() -> None:
    result = Datasource().load(
        {
            "database_name": "db",
            "datasource_name": "table",
            "schema": "public",
            "datasource_type": "table",
            "catalog": "cat",
        }
    )
    assert result["database_name"] == "db"
    assert result["catalog"] == "cat"


def test_datasource_schema_invalid_type() -> None:
    with pytest.raises(ValidationError) as exc_info:
        Datasource().load(
            {
                "datasource_name": "table",
                "datasource_type": "invalid_type",
            }
        )
    assert "datasource_type" in exc_info.value.messages


def test_datasource_schema_missing_required_type() -> None:
    with pytest.raises(ValidationError) as exc_info:
        Datasource().load({"datasource_name": "table"})
    assert "datasource_type" in exc_info.value.messages


def test_datasource_schema_null_catalog() -> None:
    result = Datasource().load(
        {
            "datasource_type": "table",
            "catalog": None,
        }
    )
    assert result["catalog"] is None


def test_datasource_schema_all_valid_types() -> None:
    valid_types = ["table", "dataset", "query", "saved_query", "view"]
    for ds_type in valid_types:
        result = Datasource().load({"datasource_type": ds_type})
        assert result["datasource_type"] == ds_type
