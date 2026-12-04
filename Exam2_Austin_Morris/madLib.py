"""
This program generates a mad lib style story with inputs from the user

Author Austin Morris
Date: December 3 2026
"""
def collect_user_inputs(filename, prompts):
    """
    Collects input and saves it to a file

    Parameters
    filename = file name
    prompts = list of prompts provided
    
    returns
    nothing
    """
    with open(filename, "w") as outfile:
        for prompt in prompts:
            resposne = input(f"Please enter a {prompt}: ")
            outfile.write(resposne + "\n")


def generate_mad_libs(filename, storyline):
        """
        takes user respose and generates the story

        Parameters
        filename contains responses
        storyline contains placholders for the story
        
        returns
        nothing
        """
        with open(filename, "r") as infile:
            responses = infile.read().splitlines()

        placeholder_count = storyline.count("BB")
        responses_count = len(responses)
        if responses_count == placeholder_count:
            for i in responses:
                storyline = storyline.replace("BB", i, 1)
            print(storyline)
        else:
            print("Error: The number of inputs does not match the number of placeholders in the story.")