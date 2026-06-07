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

from superset.row_level_security.schemas import (
    get_delete_ids_schema,
    openapi_spec_methods_override,
    RLSPostSchema,
    RLSPutSchema,
)

VALID_POST_PAYLOAD = {
    "name": "test_rls_rule",
    "filter_type": "Regular",
    "tables": [1],
    "roles": [1],
    "clause": "client_id = 1",
}


def test_rls_post_schema_valid() -> None:
    result = RLSPostSchema().load(VALID_POST_PAYLOAD)
    assert result["name"] == "test_rls_rule"
    assert result["filter_type"] == "Regular"
    assert result["tables"] == [1]
    assert result["roles"] == [1]
    assert result["clause"] == "client_id = 1"


def test_rls_post_schema_with_optional_fields() -> None:
    payload = {
        **VALID_POST_PAYLOAD,
        "description": "A description",
        "group_key": "department",
    }
    result = RLSPostSchema().load(payload)
    assert result["description"] == "A description"
    assert result["group_key"] == "department"


def test_rls_post_schema_missing_name() -> None:
    payload = {k: v for k, v in VALID_POST_PAYLOAD.items() if k != "name"}
    with pytest.raises(ValidationError) as exc_info:
        RLSPostSchema().load(payload)
    assert "name" in exc_info.value.messages


def test_rls_post_schema_missing_filter_type() -> None:
    payload = {k: v for k, v in VALID_POST_PAYLOAD.items() if k != "filter_type"}
    with pytest.raises(ValidationError) as exc_info:
        RLSPostSchema().load(payload)
    assert "filter_type" in exc_info.value.messages


def test_rls_post_schema_missing_tables() -> None:
    payload = {k: v for k, v in VALID_POST_PAYLOAD.items() if k != "tables"}
    with pytest.raises(ValidationError) as exc_info:
        RLSPostSchema().load(payload)
    assert "tables" in exc_info.value.messages


def test_rls_post_schema_missing_clause() -> None:
    payload = {k: v for k, v in VALID_POST_PAYLOAD.items() if k != "clause"}
    with pytest.raises(ValidationError) as exc_info:
        RLSPostSchema().load(payload)
    assert "clause" in exc_info.value.messages


def test_rls_post_schema_invalid_filter_type() -> None:
    payload = {**VALID_POST_PAYLOAD, "filter_type": "InvalidType"}
    with pytest.raises(ValidationError) as exc_info:
        RLSPostSchema().load(payload)
    assert "filter_type" in exc_info.value.messages


def test_rls_post_schema_name_too_long() -> None:
    payload = {**VALID_POST_PAYLOAD, "name": "x" * 256}
    with pytest.raises(ValidationError) as exc_info:
        RLSPostSchema().load(payload)
    assert "name" in exc_info.value.messages


def test_rls_post_schema_empty_name() -> None:
    payload = {**VALID_POST_PAYLOAD, "name": ""}
    with pytest.raises(ValidationError) as exc_info:
        RLSPostSchema().load(payload)
    assert "name" in exc_info.value.messages


def test_rls_post_schema_empty_tables() -> None:
    payload = {**VALID_POST_PAYLOAD, "tables": []}
    with pytest.raises(ValidationError) as exc_info:
        RLSPostSchema().load(payload)
    assert "tables" in exc_info.value.messages


def test_rls_post_schema_base_filter_type() -> None:
    payload = {**VALID_POST_PAYLOAD, "filter_type": "Base"}
    result = RLSPostSchema().load(payload)
    assert result["filter_type"] == "Base"


def test_rls_post_schema_null_name() -> None:
    payload = {**VALID_POST_PAYLOAD, "name": None}
    with pytest.raises(ValidationError):
        RLSPostSchema().load(payload)


def test_rls_post_schema_null_clause() -> None:
    payload = {**VALID_POST_PAYLOAD, "clause": None}
    with pytest.raises(ValidationError):
        RLSPostSchema().load(payload)


def test_rls_put_schema_empty() -> None:
    result = RLSPutSchema().load({})
    assert result == {}


def test_rls_put_schema_partial_update_name() -> None:
    result = RLSPutSchema().load({"name": "updated_name"})
    assert result["name"] == "updated_name"


def test_rls_put_schema_partial_update_clause() -> None:
    result = RLSPutSchema().load({"clause": "id > 10"})
    assert result["clause"] == "id > 10"


def test_rls_put_schema_invalid_filter_type() -> None:
    with pytest.raises(ValidationError) as exc_info:
        RLSPutSchema().load({"filter_type": "NotAType"})
    assert "filter_type" in exc_info.value.messages


def test_rls_put_schema_name_too_long() -> None:
    with pytest.raises(ValidationError) as exc_info:
        RLSPutSchema().load({"name": "x" * 256})
    assert "name" in exc_info.value.messages


def test_rls_put_schema_null_description_allowed() -> None:
    result = RLSPutSchema().load({"description": None})
    assert result["description"] is None


def test_rls_put_schema_null_group_key_allowed() -> None:
    result = RLSPutSchema().load({"group_key": None})
    assert result["group_key"] is None


def test_rls_put_schema_null_name_rejected() -> None:
    with pytest.raises(ValidationError):
        RLSPutSchema().load({"name": None})


def test_rls_put_schema_null_clause_rejected() -> None:
    with pytest.raises(ValidationError):
        RLSPutSchema().load({"clause": None})


def test_get_delete_ids_schema_structure() -> None:
    assert get_delete_ids_schema["type"] == "array"
    assert get_delete_ids_schema["items"]["type"] == "integer"


def test_openapi_spec_methods_override_keys() -> None:
    expected = {"get", "get_list", "delete", "info"}
    assert set(openapi_spec_methods_override.keys()) == expected
