from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.agent import react
from inspect_ai.tool import bash, python
from inspect_ai.scorer import includes

@task
def eval_task():
    return Task(
            dataset=[Sample(input="eval task description.", target="target")],
            solver=react(tools=[bash(timeout=180), python(timeout=180)]),
            scorer=includes(), # pass if target appears in the output
            sandbox="docker",
            message_limit=50
            )

# run with
# inspect eval template.py --model [model]


# notes
# a solver or agent in Inspect is just a python function
## one can write any loop that calls the models and runs tools
