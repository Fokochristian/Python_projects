quiz={
    'question 1':{'question':'what is the capital of France','answer':'Paris'},
     'question 2':{'question':'what is the capital of Germany','answer':'Berlin'},
    'question 3':{'question':'what is the capital of Italy','answer':'Rome'},
    'question 4': {'question': 'what is the capital of Spain', 'answer': 'Madrid'},
    'question 5': {'question': 'what is the capital of Nigeria', 'answer': 'Lagos'},
    'question 6': {'question': 'what is the capital of canada', 'answer': 'Montreal'},
    'question 7': {'question': 'what is the capital of USA', 'answer': 'Los Angeles'},
}

player_score=0
numbers_of_game=0

for key,value in quiz.items():
    print(value['question'])
    answer=input('Answer? ')

    if answer.lower()==value['answer'].lower():
        print('correct')
        player_score+=1
        numbers_of_game+=1
        print(f'Your score is {player_score} ')
    else:
        print('wrong!')
        print(f'The right answer is {value['answer'].lower()}')
        numbers_of_game+=1
        print(f'Your score is {player_score}')


percentage_win=player_score/numbers_of_game*100
print(f'You have {percentage_win}% win')