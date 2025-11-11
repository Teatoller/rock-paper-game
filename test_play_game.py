from unittest.mock import patch
import game


def test_player_wins(capsys):
    inputs = ['rock', 'quit']
    with patch('builtins.input', side_effect=inputs), \
         patch('random.choice', return_value='scissors'):
        game.play_game()
    captured = capsys.readouterr()
    assert "You win!" in captured.out
    assert "Final Scores - You: 1, Computer: 0" in captured.out
    assert "Congratulations! You are the overall winner!" in captured.out


def test_round_tie(capsys):
    inputs = ['rock', 'quit']
    with patch('builtins.input', side_effect=inputs), \
         patch('random.choice', return_value='rock'):
        game.play_game()
    captured = capsys.readouterr()
    assert "It's a tie!" in captured.out
    assert "Final Scores - You: 0, Computer: 0" in captured.out
    assert "The game ended in a tie!" in captured.out


def test_invalid_choice_shows_message(capsys):
    inputs = ['banana', 'quit']
    # random.choice won't be called, but patch it defensively
    with patch('builtins.input', side_effect=inputs), \
         patch('random.choice', return_value='rock'):
        game.play_game()
    captured = capsys.readouterr()
    assert "Invalid choice. Please try again." in captured.out
    assert "Final Scores - You: 0, Computer: 0" in captured.out


def test_computer_wins(capsys):
    inputs = ['rock', 'quit']
    with patch('builtins.input', side_effect=inputs), \
         patch('random.choice', return_value='paper'):
        game.play_game()
    captured = capsys.readouterr()
    assert "Computer wins!" in captured.out
    assert "Final Scores - You: 0, Computer: 1" in captured.out
    assert "Computer is the overall winner! Better luck next time." in captured.out


def test_case_insensitivity(capsys):
    inputs = ['ROCK', 'quit']
    with patch('builtins.input', side_effect=inputs), \
         patch('random.choice', return_value='scissors'):
        game.play_game()
    captured = capsys.readouterr()
    assert "You win!" in captured.out


def test_welcome_message_displayed(capsys):
    inputs = ['quit']
    with patch('builtins.input', side_effect=inputs):
        game.play_game()
    captured = capsys.readouterr()
    assert "Welcome to Rock, Paper, Scissors!" in captured.out


def test_thanks_message_at_end(capsys):
    inputs = ['quit']
    with patch('builtins.input', side_effect=inputs):
        game.play_game()
    captured = capsys.readouterr()
    assert "Thanks for playing!" in captured.out


def test_paper_beats_rock(capsys):
    inputs = ['paper', 'quit']
    with patch('builtins.input', side_effect=inputs), \
         patch('random.choice', return_value='rock'):
        game.play_game()
    captured = capsys.readouterr()
    assert "You win!" in captured.out


def test_scissors_beats_paper(capsys):
    inputs = ['scissors', 'quit']
    with patch('builtins.input', side_effect=inputs), \
         patch('random.choice', return_value='paper'):
        game.play_game()
    captured = capsys.readouterr()
    assert "You win!" in captured.out