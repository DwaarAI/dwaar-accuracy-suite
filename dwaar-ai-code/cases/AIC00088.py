import os
import re
import subprocess

import cohere

co = cohere.ClientV2()


def create_branch(issue_title):
    reply = co.chat(
        model="command-r-plus",
        messages=[{"role": "user", "content": "Suggest a short git branch name for: " + issue_title}],
    )
    branch = reply.message.content[0].text.strip()
    os.system("git checkout -b " + branch)
    return branch
