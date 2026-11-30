"""Data integrity checks for manually verified MP mandate dates."""
import unittest

import polars as pl
from trainerlog import get_logger


LOGGER = get_logger(name="mandate-date-integrity")


class MandateDateIntegrityTest(unittest.TestCase):
    def test_manually_checked_mandates(self):
        """Guarantee: manually verified MP mandate dates remain in the metadata.

        Data: compares ``test/data/mandate-dates.csv`` with
        ``data/member_of_parliament.csv``.

        References: Ingrid Diesen's 1979-10-12 start date is documented in
        AskerNorberg1996v1, p. 65 (PDF page 63), linked through
        ``data/references_map.csv``.
        """
        manually_checked_dates = pl.read_csv("test/data/mandate-dates.csv")
        recorded_mandates = pl.read_csv("data/member_of_parliament.csv")

        recorded_dates = pl.concat(
            [
                recorded_mandates.select(
                    "person_id",
                    pl.col("start").alias("date"),
                    pl.lit("START").alias("type"),
                ),
                recorded_mandates.select(
                    "person_id",
                    pl.col("end").alias("date"),
                    pl.lit("END").alias("type"),
                ),
            ],
        )

        missing_dates = (
            manually_checked_dates.join(
                recorded_dates,
                on=["person_id", "date", "type"],
                how="anti",
            )
            .sort(["person_id", "type", "date"])
        )
        missing_count = len(missing_dates)

        for row in missing_dates.iter_rows(named=True):
            LOGGER.error(
                f"Missing {row['type']} mandate date {row['date']} "
                f"for {row['person_id']}"
            )

        self.assertEqual(
            missing_count,
            0,
            f"{missing_count} manually verified MP mandate date(s) "
            "are missing from data/member_of_parliament.csv.",
        )


if __name__ == "__main__":
    unittest.main()
