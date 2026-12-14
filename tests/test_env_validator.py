import unittest
from src.env_validator import parse_env, validate_env


class TestEnvValidator(unittest.TestCase):
    def test_parse_quotes_and_comments(self):
        parsed = parse_env('# comment\nAPI_KEY="secret123"\nPORT=8080\n')
        self.assertEqual(parsed, {"API_KEY": "secret123", "PORT": "8080"})

    def test_validate_detects_missing_empty_extra(self):
        example = "DB_URL=\nSECRET_KEY=\n"
        actual = "DB_URL=\nDEBUG=true\n"
        res = validate_env(actual, example)
        self.assertFalse(res.is_valid)
        self.assertEqual(res.missing_keys, ("SECRET_KEY",))
        self.assertEqual(res.empty_keys, ("DB_URL",))
        self.assertEqual(res.extra_keys, ("DEBUG",))


if __name__ == "__main__":
    unittest.main()
