########################################################
# Solution Code for CS 161P Exam 2
# Task: Mad Lib Program
# Author: Austin Morris
# Date: 12/3/26
# Filename: main.py
# Folder: Exam-2-Python/Exam2_Austin_Morris
# Github Repo: https://github.com/VeloxVenari/Exam-2-Python.git
########################################################
from madLib import collect_user_inputs, generate_mad_libs

def main():
    # Read in the prompts
    with open('prompts', 'r') as infile:
        prompts = infile.read().splitlines()

    # Collect user inputs and save them to a file
    inputsF = 'user_inputs'
    collect_user_inputs(inputsF, prompts)

    # Read in the storyline
    with open('storyline', 'r') as infile:
        storyline = infile.read()

    print()

    # Generate and display the Mad Lib story
    generate_mad_libs(inputsF, storyline)

if __name__ == '__main__':
    main()