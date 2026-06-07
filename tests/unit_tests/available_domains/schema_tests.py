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

from superset.available_domains.schemas import AvailableDomainsSchema


def test_available_domains_schema_with_domains() -> None:
    result = AvailableDomainsSchema().dump(
        {"domains": ["https://a.example.com", "https://b.example.com"]}
    )
    assert result["domains"] == ["https://a.example.com", "https://b.example.com"]


def test_available_domains_schema_empty_list() -> None:
    result = AvailableDomainsSchema().dump({"domains": []})
    assert result["domains"] == []


def test_available_domains_schema_single_domain() -> None:
    result = AvailableDomainsSchema().dump(
        {"domains": ["https://superset.example.com"]}
    )
    assert result["domains"] == ["https://superset.example.com"]


def test_available_domains_schema_load_with_domains() -> None:
    result = AvailableDomainsSchema().load({"domains": ["https://a.com"]})
    assert result["domains"] == ["https://a.com"]


def test_available_domains_schema_load_empty() -> None:
    result = AvailableDomainsSchema().load({})
    assert result == {}


def test_available_domains_schema_dump_missing_key() -> None:
    result = AvailableDomainsSchema().dump({})
    assert result == {}


def test_available_domains_schema_none_value() -> None:
    result = AvailableDomainsSchema().dump({"domains": None})
    assert result["domains"] is None
