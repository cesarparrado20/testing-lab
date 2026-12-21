"""Selecciona el presupuesto de exploración sin cambiar las pruebas."""

import os

from hypothesis import settings

settings.register_profile("dev", max_examples=60, stateful_step_count=25, deadline=None)
settings.register_profile("ci", max_examples=200, stateful_step_count=50,
                          derandomize=True, deadline=None)
settings.load_profile(os.getenv("HYPOTHESIS_PROFILE", "dev"))
