from turtle import _Screen, Screen, Turtle
from pandas import read_csv

raphael:Turtle = Turtle()
canvas:_Screen = Screen()
canvas.title('U.S. States Game')

blank_states_image = './blank_states_img.gif'
canvas.addshape(blank_states_image)
raphael.shape(blank_states_image)

states_data = read_csv('./50_states.csv')
learnt_states = []

def write_state(name:str, coords:tuple[int, int]):
  tim_the_writer:Turtle = Turtle()
  tim_the_writer.hideturtle()
  tim_the_writer.penup()
  tim_the_writer.speed('fastest')
  tim_the_writer.goto(coords)
  tim_the_writer.write(name)
  
while len(learnt_states) < len(states_data):  
  guessed_state = str(canvas.textinput(
        title=f"{len(learnt_states)}/{len(states_data)} States Correct",
        prompt="What's another state's name?"
    )).title()

  if guessed_state == 'Exit':
     for state in learnt_states:
        non_learnt_states = states_data[states_data.state != state]
        non_learnt_states.to_csv('non_learnt_states.csv')
     break

  if guessed_state in states_data.state.values:
        row = states_data[states_data.state == guessed_state].iloc[0]
        coords = (int(row.x), int(row.y))
        write_state(guessed_state, coords)
        learnt_states.append(guessed_state)