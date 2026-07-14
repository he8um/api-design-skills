from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest

from jsonschema import Draft202012Validator
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "api-design-skills" / "scripts"
sys.path.insert(0, str(SCRIPTS))


def load(name: str):
    path = SCRIPTS / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


blueprint = load("validate_api_blueprint")
openapi = load("audit_openapi")
asyncapi = load("validate_asyncapi")
compare = load("compare_openapi_contracts")
package_audit = load("audit_api_package")


class ValidatorTests(unittest.TestCase):
    def test_valid_blueprint(self):
        data = json.loads((ROOT / "examples" / "api-blueprint.json").read_text())
        errors, warnings = blueprint.validate(data)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_invalid_blueprint(self):
        errors, _ = blueprint.validate({"metadata": {}})
        self.assertTrue(any("missing top-level" in item for item in errors))

    def test_openapi_example(self):
        doc = openapi.load_document(ROOT / "examples" / "openapi.yaml")
        errors, warnings = openapi.audit(doc)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_openapi_rejects_query_api_key(self):
        doc = {
            "openapi": "3.1.0",
            "info": {"title": "x", "version": "1", "summary": "x"},
            "paths": {"/x": {"get": {"operationId": "getX", "summary": "x", "responses": {"200": {"description": "ok"}}}}},
            "components": {"securitySchemes": {"bad": {"type": "apiKey", "in": "query", "name": "key"}}}
        }
        errors, _ = openapi.audit(doc)
        self.assertTrue(any("query" in item for item in errors))

    def test_asyncapi_example(self):
        doc = asyncapi.load_document(ROOT / "examples" / "asyncapi.yaml")
        errors, warnings = asyncapi.validate(doc)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_compare_removed_operation(self):
        old = {"paths": {"/x": {"get": {"responses": {"200": {}}}}}}
        new = {"paths": {}}
        findings = compare.compare(old, new)
        self.assertTrue(any(item["classification"] == "breaking" for item in findings))

    def test_compare_additive_operation(self):
        old = {"paths": {}}
        new = {"paths": {"/x": {"get": {"responses": {"200": {}}}}}}
        findings = compare.compare(old, new)
        self.assertFalse(any(item["classification"] == "breaking" for item in findings))

    def test_package_audit_detects_secret(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("test")
            (root / "openapi.yaml").write_text("api" + "_key: " + "A" * 24)
            errors, _ = package_audit.audit(root)
            self.assertTrue(errors)

    def test_package_audit_repo(self):
        errors, _ = package_audit.audit(ROOT)
        self.assertEqual(errors, [])

    def test_blueprint_json_schema(self):
        schema = json.loads((ROOT / "api-design-skills" / "assets" / "api-blueprint.schema.json").read_text())
        instance = json.loads((ROOT / "examples" / "api-blueprint.json").read_text())
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(instance)

    def test_security_profile_json_schema(self):
        schema = json.loads((ROOT / "api-design-skills" / "assets" / "api-security-profile.schema.json").read_text())
        instance = json.loads((ROOT / "examples" / "api-security-profile.json").read_text())
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(instance)


if __name__ == "__main__":
    unittest.main()
