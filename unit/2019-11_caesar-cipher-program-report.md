---
title: "Caesar Cipher Program Report"
author: Monty Bryant
date: 2019-11-15
unit: "EMAT10007 Introduction to Computer Programming (University of Bristol, 2019/20), Assignment 1"
source: "Google Doc 'Caesar Cipher Program Report' in Monty's Google Drive"
copied: 2026-12-07
---

> Copied word for word from the Google Doc on 2026-12-07. This is the report for the unit's first assignment, the "Small Project", submitted on Blackboard as `Caesar Cipher.zip` (61 KB) on 15 November 2019. The code itself did not survive. The first paragraph is the assignment's prompt, left in the doc.

# Caesar Cipher Program Report

discuss your implementation and any design choices. For example, why you chose to use a specific data structure or how you improved the reusability of your code.

`ALPHABET = ('A', 'B', 'C', … 'Z')`

The program starts defining the Alphabet constant which I chose to put as type tuple.
A tuple makes sense here because the alphabet should never be changed and furthermore, it is important for the encryption process that the letters are in order.

`CipherMode()`

A while loop was used in this function to require that some input is needed before continuing - only an ‘e’ for encrypt or a ‘d’ for decrypt will let the program continue.

`Encryption(Line, -RotationValue)`

Rather than write a whole new function for decryption, the existing Encryption function can be used by passing in a negative RotationValue, this helps reduce repeated code.

`TypeMessage()`

By making the message input a function it means it can be called at any point in the code when a new message from the user is wanted, this improves the reusability of the code.
The while loop allows the user to enter multiple lines of text, where each line gets added to a list.
Adding it to a list rather than a string means each line can be looked at independently.

`UniqueWords = len(set(MessageWordList))`

Here I used a set because sets get rid of any repeat entries and so it will leave just the unique entries.

`from collections import Counter`

In order to count the most common letters and words in the message, I used the imported Counter() function.
Importing a function saves time and makes for cleaner code than writing it from scratch

`.most_common(10)`

This function allows you to return a list of the 10 most common elements
