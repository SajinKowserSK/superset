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
from flask_appbuilder.models.sqla.interface import SQLAInterface
from sqlalchemy.orm.session import Session

from superset.css_templates.filters import CssTemplateAllTextFilter
from superset.models.core import CssTemplate


def test_css_template_all_text_filter_attributes() -> None:
    filt = CssTemplateAllTextFilter("template_name", SQLAInterface(CssTemplate))
    assert filt.arg_name == "css_template_all_text"


@pytest.mark.parametrize("value", ["dark", "global", "bootstrap"])
def test_css_template_all_text_filter_applies_ilike(
    session: Session, value: str
) -> None:
    query = session.query(CssTemplate)
    filt = CssTemplateAllTextFilter("template_name", SQLAInterface(CssTemplate))
    result = filt.apply(query, value)
    compiled = str(
        result.statement.compile(
            session.get_bind(), compile_kwargs={"literal_binds": True}
        )
    )
    assert f"%{value}%" in compiled
    assert "template_name" in compiled
    assert "css" in compiled


@pytest.mark.parametrize("value", ["", None])
def test_css_template_all_text_filter_empty_value_returns_unmodified_query(
    session: Session, value: str
) -> None:
    query = session.query(CssTemplate)
    filt = CssTemplateAllTextFilter("template_name", SQLAInterface(CssTemplate))
    result = filt.apply(query, value)
    assert str(result.statement.compile(session.get_bind())) == str(
        query.statement.compile(session.get_bind())
    )
