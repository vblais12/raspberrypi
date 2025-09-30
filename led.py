import RPi.GPIO as GPIO    # Library to manage LEDs
from gpiozero import *     # Library to manae LEDs
from time import sleep     # Library for time/tempo management
import random 		   # Library to generate random time
from signal import pause   # For testing purposes (not used in final code)

led1 = LED(14)   # white LED for player 1
led2 = LED(20)   # blue LED for player 2
led3 = LED(15)   # red LED for game logic
led4 = LED(16)   # green LED for game logic
button1 = Button(24) # player 1 button
button2 = Button(25) # player 2 button
player1score = 0
player2score = 0
round = 0
gameOver = False

# print rules of the game
def printRules():
	print("Hello and welcome to the number guessing game!")
	print("The red LED will turn on once the game starts. When the green LED turns on, first player to hit the button wins a point")
	print("First player to 3 points win!")

# turns off all LEDs
def turnOffAll():
	led1.off()
	led2.off()
	led3.off()
	led4.off()

# All LEDs will blink
def blinkAll():
	for i in range(2):
                led1.blink()
                sleep(0.3)
                led4.blink()
                sleep(0.3)
                led3.blink()
                sleep(0.3)
                led2.blink()
                sleep(0.3)

# First animation
def animation1():
	led1.on()
	sleep(1)
	led3.on()
	sleep(1)
	led4.on()
	sleep(1)
	led2.on()
	sleep(2)


# Light show before the game starts
def lightShow():
	animation1()
	turnOffAll()
	blinkAll()
	turnOffAll()

# prints scores
def printScore(player1, player2):
	print(f"{player1}: {player1score}, {player2}: {player2score}")

# Output winning message + lights up winner's LED
def gameWon(winner, winnerScore, loserScore, led):
	print(f"{winner} won the game {winnerScore} - {loserScore}. Congrats!!")
	for i in range(20):
		led.blink()
		sleep(0.2)
		led.blink()
		sleep(0.2)

printRules()   # output rules to the screen

player1 = input("Player 1, what's you name?")  # get Player's names
player2 = input("Player 2, what's your name?")

print(f"Alright {player1} and {player2}, lets play!")  # message & LED animation
lightShow()

print(f"{player1} and {player2} please press your buttons ({player1} first, then {player2}) .Once both player's LEDs are on, the game will start!")
button1.wait_for_press()
led1.on()
button2.wait_for_press()
led2.on()
sleep(1)

while gameOver == False:
	round += 1
	print(f"Start of round {round}")
	turnOffAll()
	led3.on()
	waitTime = random.uniform(2, 10)    # random waitime generated 
	sleep(waitTime)
	led3.off()                          # red LED turns off
	led4.on()			    # green LED turns on (round starts)
	while True:
		if button1.is_pressed:
			led1.on()
			print(f"{player1} wins the round!")
			player1score += 1
			printScore(player1, player2)
			if player1score == 4:
				gameOver = True
				gameWon(player1, player1score, player2score, led1)
			break
		if button2.is_pressed:
			led2.on()
			print(f"{player2} wins the round!")
			player2score += 1
			printScore(player1, player2)
			if player2score == 4:
				gameOver = True
				gameWon(player2, player2score, player1score, led2)
			break
	sleep(3)




