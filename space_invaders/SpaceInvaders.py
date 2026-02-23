from Game import Game
from MainMenu import MainMenu
from SecondMenu import SecondMenu
from ThirdMenu import ThirdMenu
from GamePlay import GamePlay


game = Game("Space Invaders", 800, 800 )
main_menu = MainMenu(game.screen)
game_play = GamePlay(game.screen)
main_menu.gameplay_scene = game_play
game_play.main_menu = main_menu
second_menu = SecondMenu ()
third_menu = ThirdMenu()


main_menu.second_menu = second_menu
second_menu.main_menu = main_menu
main_menu.third_menu = third_menu
third_menu.main_menu = main_menu


game.run(main_menu)