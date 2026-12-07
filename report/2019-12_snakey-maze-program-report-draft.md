---
title: "Snakey Maze Program Report Draft"
author: Monty Bryant
date: 2019-12
unit: "EMAT10007 Introduction to Computer Programming (University of Bristol, 2019/20)"
source: "Google Doc 'Snakey Maze Program Report Draft' in Monty's Google Drive"
copied: 2026-12-07
---

> Copied word for word from the Google Doc on 2026-12-07. The earlier draft of the [final report](2019-12_snakey-maze-program-report-final.md). It differs in one detail: here the fix for cluttered trails is a dark border round the snake's head; by the final version, a crash clears the trail instead.

# Program Report

## Program Design And Structure

A well-structured program uses appropriate data structures, has a logical order and avoids excessive repetition. This will also improve the robustness of the program and prevent bugs as the program grows in size and complexity.

I wanted to build a maze game with a snake to navigate the map. To do this pygame was used as it has much functionality built in to build graphical games.

First, Constants were defined, they will remain the same during the entire running of the program. The constants are tuples to make sure they can’t be changed after they have been set and put them in all capitals to make them easy to see throughout the code.

In order to create the map for a level I initially started creating many different Pygame Rects and positioning them to create a map. However, this was a slow and difficult process and would not allow me to create complex maps quickly. I started researching online and stumbled across a better method (“Rect Collision Response,” 2011), which I adapted to fit my game.

With this new method to create level maps, a tuple of strings was created that represents each line of the screen for a level in the game. This allowed me to visualise what the map would look like within the code which made it quicker and easier to modify the map layout and put objects where I wanted them to be on the map.

Next, Classes were defined. Pygame has built-in functionality for creating a sprite class so I created a Player sprite class to display a snake to be controlled by the user.

When I first started making my game I was having difficulty with implementing this class but I read this guide - Improve Your Python: Python Classes and Object-Oriented Programming - and that helped me with my implementation (Knupp, 2014).

Next, Functions were defined. The DisplayText function can be called whenever text needs to be displayed and this reduces repetition within the program.

Next, I defined my Variables to be initialised before getting into the main program loop. These variables will change as things happen within the game.

Finally, we get to the Main Program where logic of the game is implemented. It starts by defining a for loop that will run for the whole time the game is running that will cycle through each level to create the data for each map to be drawn.

Once I had created the base game I then looked to add addtionaly functionality such as adding in graphical images to the map this improved the look of the game.

I also added functionality allowing the player to be able to enter their name at the beginning, I initially thought that using the Tkinter module would be the best way to implement this functionality. However, when trying to import this module it would persistently crash my entire laptop each time I ran the program.

I then looked for other methods to implement this and I found a StackOverflow detailing how to create a text input box with Pygame (How to create a text input box with pygame?, 2016). This helped me to implement this functionality.

Finally, I added a high score functionality which would save the users time and name to a file if they beat the existing high score. I discovered that one of the most efficient ways to do this was to read and write to the files line by line.

## Game Usability

I chose to put an image of snakehead as the player to make the game more visually appealing and I wanted the snake to leave a trail so the user can see the paths they have previously tried. However, when playing, users reported that it was difficult to see where the snake was when all of the trails were displayed. To help solve this I added a dark border around the image so that it is more clear where the snakehead is when navigating over previous trails. This enhanced playability.

## Future Development

If I had more time I would implement multiplayer functionality. I would allow the user to select 2 or even 3 player gameplay, and allow these players to compete against one another. My player class could be called again in order to archive as well as some other code.

## Sources

Knupp, J., 2014. Improve Your Python: Python Classes and Object Oriented Programming [WWW Document]. URL https://jeffknupp.com/blog/2014/06/18/improve-your-python-python-classes-and-object-oriented-programming// (accessed 12.11.19).

Python - How to create a text input box with pygame? [WWW Document], 2016. . Stack Overflow. URL https://stackoverflow.com/questions/46390231/how-to-create-a-text-input-box-with-pygame (accessed 12.11.19).

Rect Collision Response [WWW Document], 2011. URL https://www.pygame.org/project/1061 (accessed 12.13.19).
