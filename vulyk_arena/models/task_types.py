# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from vulyk.models.task_types import AbstractTaskType

from vulyk_arena.models.tasks import ArenaAnswer, ArenaTask


class ArenaTaskType(AbstractTaskType):
    """
    Pairwise translation comparison task type for Vulyk.
    """

    answer_model = ArenaAnswer
    task_model = ArenaTask

    name = "Порівняння перекладів"
    description = "Оберіть кращий переклад з двох запропонованих варіантів"

    template = "base.html"
    helptext_template = "help.html"
    type_name = "arena_task"

    redundancy = 1

    JS_ASSETS = [
        "static/scripts/handlebars.js",
        "static/scripts/base.js",
    ]

    CSS_ASSETS = [
        "static/styles/base.css",
    ]
