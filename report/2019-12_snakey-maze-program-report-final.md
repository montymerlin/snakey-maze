---
title: "Snakey Maze Program Report - Final"
author: Monty Bryant
date: 2019-12-16
unit: "EMAT10007 Introduction to Computer Programming (University of Bristol, 2019/20)"
source: "Google Doc 'Snakey Maze Program Report - Final' in Monty's Google Drive"
copied: 2026-12-07
---

> Copied word for word from the Google Doc on 2026-12-07. It was written for the Assignment 2 submission of 16 December 2019 and describes the submitted version of the game, which had more than the surviving `v11.py`: map images, a name-entry box and a high-score file.

# Program Report

Snakey Maze is a game where users have to navigate a snake through a maze to reach the snake hole, taking the user to the next level. Pygame was used because I decided to build a graphical game as opposed to a text-based game as I thought this would be fun and challenging.

## Initial Game Design

Initially when designing the user control of the snake I wanted the arrow keys to control the angle of the snake in a free-flowing movement. However, after doing some research I discovered that this would involve complex maths such as vectors and trigonometry and within the limited time frame for this project I wanted to focus on other elements such as the graphics. Therefore, instead of this, right-angle turns were used to control the direction of travel for the snake which could be easily implemented with an if statement.

In order to create the map for a level I initially started creating many different Pygame Rects and positioning them to create a map. However, this was a slow and difficult process and would not allow me to create complex maps quickly. I started researching online and stumbled across a better method (“Rect Collision Response,” 2011), which I adapted to fit my game. With this new method to create level maps, a tuple of strings was created that represents each line of the screen for a level in the game. 0 = Wall, S = Speed, E = WinLevel. This allowed me to visualise what the map would look like within the code which made it quicker and easier to modify the map layout and put objects where I wanted them to be on the map. I made the level constant a tuple to make sure it couldn’t be changed after they had initially been set. Furthermore, all constants that were defined at the beginning of the program were put in all capitals to make them easy to see throughout the code.

A Player sprite class was created in order to access built-in functionality in Pygame for creating sprites. In the future, if multiplayer functionality was added, this class could be called to easily add more players to the game. A DisplayText function was also created to be called whenever text needs to be displayed on the screen. This reduced repetition within the code.

For the main program logic, a loop was set up to keep the game running through each level of the game until the user completes the game. This loop can be exited if the user clicks the exit button of the window and pygame.quit() will be run. However, I found that even though the game would quit, error messages would appear. To solve this, sys was imported at the beginning of my code and sys.exit() is executed after pygame.quit() in order to halt any further running of python code. This quit the whole program as opposed to just the instance of pygame.

## Additional Functionality and Design

Once I had created the base game I then looked to add additional functionality such as adding in graphical images to the map using pygame.image.load(). This improved the look of the game.

I also added functionality allowing the player to be able to enter their name at the beginning, I initially thought that using the Tkinter module would be the best way to implement this functionality. However, when trying to import this module it would persistently crash my entire laptop each time I ran the program. I then looked for other methods to implement this and I found a StackOverflow detailing how to create a text input box with Pygame (How to create a text input box with pygame?, 2016). This helped me to implement this functionality.

Finally, I added a high score functionality which would save the users time and name to a file if they beat the existing high score. I discovered that one of the most efficient ways to do this was to the built-in .readlines() function which reads the lines of a file and returns each line to a list, as well as, the .writelines() function which writes from a list to each line of the file.

## Game Usability

I chose to put an image of snakehead as the player to make the game more visually appealing and I wanted the snake to leave a trail so the user can see the path they are leaving. At first, the trail they left would stay there even after they died, this meant you could see the paths of each previous go. However, when playing, users reported that it was difficult to see where the snake was when all of the trails were displayed. To solve this each time the player dies the screen is filled in black and the map is reloaded, this clears the trail each go and this enhanced playability.

## Reflections and Future Development

If I were to do the project again I would try to get Tkinter working on my laptop so I could implement an intuitive menu screen at the beginning and end of the game. From the menu, it could allow the user to set the game difficulty (modifying the speed of the snake), as well as, select multiplayer gameplay allowing multiple players to compete against one another.

## Sources

Knupp, J., 2014. Improve Your Python: Python Classes and Object Oriented Programming [WWW Document]. URL https://jeffknupp.com/blog/2014/06/18/improve-your-python-python-classes-and-object-oriented-programming// (accessed 12.11.19).

Python - How to create a text input box with pygame? [WWW Document], 2016. . Stack Overflow. URL https://stackoverflow.com/questions/46390231/how-to-create-a-text-input-box-with-pygame (accessed 12.11.19).

Rect Collision Response [WWW Document], 2011. URL https://www.pygame.org/project/1061 (accessed 12.13.19).
