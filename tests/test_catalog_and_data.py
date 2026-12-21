"""Integrity tests for AI Movie Recommender catalog summary and serialized movie list."""

import json
import pickle
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestMovieCatalogAndArtifacts(unittest.TestCase):
    def test_catalog_summary_schema_and_bounds(self):
        catalog_path = ROOT / "src" / "data" / "catalog_summary.json"
        self.assertTrue(catalog_path.exists())
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        self.assertIsInstance(catalog, list)
        self.assertGreater(len(catalog), 4000)

        required_keys = {"id", "title", "year", "genres", "vote_average", "director"}
        for movie in catalog[:200]:
            self.assertTrue(required_keys.issubset(movie.keys()))
            self.assertIsInstance(movie["title"], str)
            self.assertTrue(len(movie["title"].strip()) > 0)
            self.assertIsInstance(movie["genres"], list)
            self.assertGreaterEqual(movie["vote_average"], 0.0)
            self.assertLessEqual(movie["vote_average"], 10.0)

    def test_movie_list_pickle_loads_non_empty(self):
        pkl_path = ROOT / "movie_list.pkl"
        self.assertTrue(pkl_path.exists())
        with pkl_path.open("rb") as f:
            movies_df = pickle.load(f)
        self.assertGreater(len(movies_df), 4000)
        self.assertIn("title", movies_df.columns)


if __name__ == "__main__":
    unittest.main()
