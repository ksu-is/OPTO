# OPTO - Project Roadmap
## Project Overview
OPTO is a Python photo storage optimizer designed to help organize its users photos and be able to free up storage on their device. The program will identify any duplicated pictures, analyze photo information, and be able to recommend photos for users to review and delete.
## Sprint 1 - Project Setup and Research
- [x] Verify that my program was approved by my professor
- [x] Create my OPTO repository on Github
- [x] Create and update my README.md file
- [x] Research existing Python project that also help with identifying duplicated photos.
- [x] Clone the existing project and review its code
- [x] Try to run the project using test images
- [x] Document my research and all testing results
- [x] Complete Sprint 1 review and log in D2L
## Sprint 1 Research and test results:
I spent time researching different python projects that could help me build OPTO and came across PyDuplicateFinder by sw4tk on Github (https://github.com/sw4tk/PyDuplicateFinder). I chose to test this and downloaded it and tested it in VS code. This program uses hashlib library which creates hashes of files and identifies which images are exact duplicates of each other. In VS code i created folders containing exact images in each. i ran the program using python3 main.py . The program called out the duplicated images (including one with different name) and ignored the non-duplicated images. This program helped me understand how i could use hashlib in my own program for OPTO.One flaw i noticed in this program is that the image has to be the exact duplicate file rather than photos that look similar. i inserted two of the same images that were simply just saved differently, and this program was not able to detect that it was the same image. 
## Sprint 2 - Beginning Development
- [x] Create the main OPTO python file
- [x] Create a folder with sample images to be used for testing
- [x] Write code to scan a folder of photos
- [x] Display photo names and the files size
- [x] Research and test hashlib for being able to identify duplicated images
- [x] Develop a basica duplicate photo detection
- [x] Test the code and document the trial and errors
- [x] Calculate potential storage savings off of duplicated images
- [x] Allow users to enter their own photo folder
For Sprint 2 I was able to create succesful code and work through spelling, indentation, and general code errors. I struggles maainly when trying to group the duplicated images. Once i fixed the issues, i scaned the five images and was able to identify te duplicated images. I used 5 sample images and included hashlib for this test. Two of the images were duplicates. I was able to add a feature that can help calculate how much storage you could save when deleting duplicated images. For my samble images it calculated that it could save 5.60MB of storage. I also tested both valid and invalid folders to make sure the program could be able to reconize if a folder exists or not when people add a folder.
## Sprint 3 - Creating presentation
- [x] Display Duplicated photo recommendations
- [x] Allow poeple to choose which duplicate images they want to keep
- [x] Calculate users total photo storage
- [x] Improve results display
- [x] Test and fix the new features
- [x] Create the powerpoint slide
- [x] Explain what problem OPTO solves
- [x] Explain OPTO's value and benefits
- [ ] Make summary of OPTO's development process
- [ ] Upload powerpoint 
For sprint 3 i improved OPTO by adding a feature that will recommed which duplicated image to delete and will allow users to choose which images they want to keep. I was also able to add a feature for calculation which calculates the total photo storage and how much storage would be left over if a duplicated image was deleted. I also improved how the results are displayed so they could be easier to understand. I ran tests to test both invalid and valid selections. For this i also created a folder containing four different images. OPTO successfully detected no duplicated images in this folder. I did have an issue where OPTO's storage summary was not displaying, but i was able to fix it so it would show. OPTO is able to make recommendations but does not delete any images. 
I began added a basic GUI for OPTO. i used Tinker and used the calculator GUI project we worked on in class to build it. I scanned the five test images successfully in a seperate window. I would like to continue building the GUI in the future to be able to make it easier to use and be able to integrate all of the features OPTO offers so far. I created a powerpoint slide which introduces and explains OPTO. It is an attractive slide meant to give you quick information on OPTO's purpose, benefit, and solution. It also shows its testing results and the developing GUI. 
## Future improvements
- [ ] Complete and test GUI 
- [ ] Explore a basic photo viewer for tracking user interactions
- [ ] Test, fix and document the program

## Existing Python Project Research
Repository name: add after research
repository url: add after research
what the code does: do after completing project
what i learned from reading the code: complete after reviewing code
testing results: complete after running the program
How this could help OPTO: complete after evaluations
