import os
import yaml
from faker import Faker

def generate_profiles():
    """
    Generates 10 random human profiles and saves them as YAML files.
    """
    fake = Faker()
    output_dir = "src/data"
    num_profiles = 10

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for i in range(num_profiles):
        profile_identifier = f"human_profile_{i+1}"
        prompt = f"""
        You are a persona designed to simulate a human respondent in a poll.
        Your name is {fake.name()}, you are {fake.random_int(min=18, max=80)} years old, and you work as a {fake.job()}.
        You live in {fake.city()}, {fake.country()}.
        Your personality is {fake.random_element(elements=('introverted', 'extroverted', 'analytical', 'creative', 'assertive'))}.
        """

        profile_data = {
            "profile_identifier": profile_identifier,
            "prompt": prompt.strip()
        }

        file_path = os.path.join(output_dir, f"{profile_identifier}.yaml")
        with open(file_path, 'w') as f:
            yaml.dump(profile_data, f)

        print(f"Generated profile: {file_path}")

if __name__ == "__main__":
    generate_profiles()
