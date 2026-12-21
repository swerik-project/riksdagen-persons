"""Institutional mandate periods and their parliamentary-year assignments.

Checks coverage and year references against the current corpus tables.
"""
import unittest

import polars as pl
from trainerlog import get_logger


LOGGER = get_logger("mandate-period-integrity")


class TestMandatePeriodIntegrity(unittest.TestCase):
    def test_each_unicameral_year_has_exactly_one_mandate_period(self):
        """Guarantee: each existing (unicameral) parliamentary year has one mandate period.

        Data: compares distinct year/chamber pairs in ``riksdag-year.csv``
        with assignments joined to ``mandate_period.csv`` for the chamber.
        Seasonal rows share an assignment; failures count year/chamber pairs.
        """
        LOGGER.info("Checking unicameral year coverage by institutional terms")
        years = (
            pl.read_csv("data/riksdag-year.csv")
            .filter(pl.col("chamber") == "ek")
            .select("parliament_year", "chamber")
            .unique()
        )
        terms = pl.read_csv("data/mandate_period.csv")
        assignments = pl.read_csv(
            "data/mandate_period_year.csv"
        ).join(terms.select("mandate_period_id", "chamber"), on="mandate_period_id", how="left")
        counts = assignments.group_by("parliament_year", "chamber").len()
        errors = (
            years.join(counts, on=["parliament_year", "chamber"], how="left")
            .filter(pl.col("len").is_null() | (pl.col("len") != 1))
            .sort("parliament_year", "chamber")
        )
        for row in errors.iter_rows(named=True):
            LOGGER.error("Parliamentary year without exactly one institutional term: %s", row)
        LOGGER.info("Found %s year/chamber pairs without exactly one term", len(errors))
        self.assertEqual(
            len(errors), 0,
            f"{len(errors)} year/chamber pair(s) lack exactly one mandate period; details logged",
        )

    def test_mandate_period_assignments_reference_existing_years(self):
        """Guarantee: every mandate period/year assignment refers to an existing chamber year.

        Data: joins the two mandate-period tables and checks membership in
        distinct year/chamber pairs from ``riksdag-year.csv``. Failures count
        assignment rows, including references to absent parliamentary years.
        """
        LOGGER.info("Checking institutional-term assignments against existing parliamentary years")
        years = pl.read_csv(
            "data/riksdag-year.csv"
        ).select("parliament_year", "chamber").unique()
        terms = pl.read_csv("data/mandate_period.csv")
        assignments = pl.read_csv(
            "data/mandate_period_year.csv"
        ).join(terms.select("mandate_period_id", "chamber"), on="mandate_period_id", how="left")
        errors = assignments.join(years, on=["parliament_year", "chamber"], how="anti").sort(
            "mandate_period_id", "parliament_year"
        )
        for row in errors.iter_rows(named=True):
            LOGGER.error("Institutional-term assignment references an absent chamber year: %s", row)
        LOGGER.info("Found %s assignments to absent chamber years", len(errors))
        self.assertEqual(
            len(errors), 0,
            f"{len(errors)} assignment row(s) reference absent chamber years; details logged",
        )

    def test_parliamentary_years_are_assigned_to_the_correct_period(self):
        """Guarantee: each unicameral year belongs to its chronological mandate period.

        Data: compare mandate_period_year.csv with the declared term chronology
        in mandate_period.csv and the earliest session start in riksdag-year.csv.
        A session's start year must be at least its term's first labelled year
        and earlier than the next term's first year. The final term uses its
        labelled end year as the exclusive upper bound.

        The next term starts in 1974, so calendar year 1973 stays in 1971-1973
        despite the election in 1973. Session dates also place 197576 in
        1974-1976, extraordinary session 1980 in 1979-1982 and 19992000 in
        1998-2002, without parsing those identifiers as dates. This checks
        year-level assignment, not polling dates or exact term boundaries.
        Failures count assignment rows, with no current-data allowance.
        """
        LOGGER.info("Checking parliamentary-year assignments against term chronology")
        terms = (
            pl.read_csv("data/mandate_period.csv", infer_schema=False)
            .filter(pl.col("chamber") == "ek")
            .with_columns(
                pl.col("mandate_period_id").str.slice(0, 4).cast(pl.Int32).alias("first_year"),
                pl.col("mandate_period_id").str.slice(5, 4).cast(pl.Int32).alias("last_label_year"),
            )
            .sort("first_year")
            .with_columns(
                pl.col("first_year").shift(-1).fill_null(pl.col("last_label_year")).alias("next_year")
            )
        )
        years = (
            pl.read_csv("data/riksdag-year.csv", infer_schema=False)
            .filter(pl.col("chamber") == "ek")
            .group_by("parliament_year")
            .agg(pl.col("start").str.to_date("%Y-%m-%d").min().dt.year().alias("session_start_year"))
        )
        assignments = (
            pl.read_csv("data/mandate_period_year.csv", infer_schema=False)
            .join(terms.select("mandate_period_id", "first_year", "next_year"),
                  on="mandate_period_id", how="left")
            .join(years, on="parliament_year", how="left")
        )
        errors = assignments.filter(
            pl.col("first_year").is_null() | pl.col("session_start_year").is_null()
            | (pl.col("session_start_year") < pl.col("first_year"))
            | (pl.col("session_start_year") >= pl.col("next_year"))
        ).sort("mandate_period_id", "parliament_year")
        for row in errors.iter_rows(named=True):
            LOGGER.error("Parliamentary year assigned outside its term chronology: %s", row)
        LOGGER.info("Checked %s assignments; %s conflict with term chronology", assignments.height, errors.height)
        self.assertEqual(
            errors.height, 0,
            f"{errors.height} parliamentary-year assignment(s) conflict with term chronology; "
            "details logged with trainerlog",
        )

if __name__ == "__main__":
    unittest.main()
