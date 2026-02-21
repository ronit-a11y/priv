import os
import random
import subprocess
from datetime import datetime, timedelta


def get_positive_int(prompt, default=20):
    while True:
        try:
            user_input = input(f"{prompt} (default {default}): ")
            if not user_input.strip():
                return default
            value = int(user_input)
            if value > 0:
                return value
            else:
                print("Please enter a positive integer.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def get_repo_path(prompt, default="."):
    while True:
        user_input = input(f"{prompt} (default current directory): ")
        if not user_input.strip():
            return default
        if os.path.isdir(user_input):
            return user_input
        else:
            print("Directory does not exist. Please enter a valid path.")


def get_filename(prompt, default="data.txt"):
    user_input = input(f"{prompt} (default {default}): ")
    if not user_input.strip():
        return default
    return user_input


# ✅ NEW FUNCTION — RANDOM DATE INSIDE SPECIFIC MONTH
def random_date_in_specific_month(year, month):
    start_date = datetime(year, month, 1)

    if month == 12:
        end_date = datetime(year + 1, 1, 1)
    else:
        end_date = datetime(year, month + 1, 1)

    total_seconds = int((end_date - start_date).total_seconds())
    random_seconds = random.randint(0, total_seconds - 1)

    return start_date + timedelta(seconds=random_seconds)


def make_commit(date, repo_path, filename, message="graph-greener!"):
    filepath = os.path.join(repo_path, filename)

    with open(filepath, "a") as f:
        f.write(f"Commit at {date.isoformat()}\n")

    subprocess.run(["git", "add", filename], cwd=repo_path)

    env = os.environ.copy()
    date_str = date.strftime("%Y-%m-%dT%H:%M:%S")
    env["GIT_AUTHOR_DATE"] = date_str
    env["GIT_COMMITTER_DATE"] = date_str

    subprocess.run(["git", "commit", "-m", message], cwd=repo_path, env=env)


def main():
    print("=" * 60)
    print("🌱 Welcome to graph-greener - Monthly Commit Generator 🌱")
    print("=" * 60)

    num_commits = get_positive_int("How many commits do you want to make", 20)
    repo_path = get_repo_path("Enter the path to your local git repository", ".")
    filename = get_filename("Enter the filename to modify for commits", "data.txt")

    # ✅ ASK USER FOR MONTH + YEAR
    year = int(input("Enter year (example 2025): "))
    month = int(input("Enter month number (1-12): "))

    print(
        f"\nMaking {num_commits} commits in repo: {repo_path}\n"
        f"Month Target: {year}-{month}\n"
        f"Modifying file: {filename}\n"
    )

    for i in range(num_commits):
        commit_date = random_date_in_specific_month(year, month)
        print(
            f"[{i+1}/{num_commits}] Committing at "
            f"{commit_date.strftime('%Y-%m-%d %H:%M:%S')}"
        )
        make_commit(commit_date, repo_path, filename)

    print("\nPushing commits to your remote repository...")
    subprocess.run(["git", "push"], cwd=repo_path)

    print("✅ All done! Check your GitHub contribution graph in a few minutes.")


if __name__ == "__main__":
    main()