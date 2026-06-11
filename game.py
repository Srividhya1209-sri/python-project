import json 
class AnimalGame:
    def __init__(self):
        self.levels =[ 
            {
                  "id" : 1,
                  "animal_name" : "Panda", 
                  "image_url" : "https://as1.ftcdn.net/v2/jpg/05/82/13/60/1000_F_582136043_2qYtmDCvDUQpGHLBx1VLqyHWo3kcd9uv.jpg", 
                  "options" : ["Fox", "Panda", "Tiger"] 
                    },
           {
                  "id" : 2,
                  "animal_name": "Tiger", 
                  "image_url": "https://png.pngtree.com/png-vector/20240724/ourlarge/pngtree-chibi-adorable-animal-png-image_12855388.png", 
                  "options": ["Tiger", "Elephant", "Giraffe"] 
                },
                          {
                                "id" : 3, 
                                "animal_name": "Elephant", 
                                "image_url": "https://as1.ftcdn.net/v2/jpg/05/82/13/60/1000_F_582136043_2qYtmDCvDUQpGHLBx1VLqyHWo3kcd9uv.jpg", 
                                "options": ["Elephant", "Monkey", "Zebra"] 
                                }
    ]
        self.score = 0
        self.current_level = 0 
    def get_next_level(self):
        if self.current_level < len(self.levels):
            level_data = self.levels[self.current_level] 
            self.current_level += 1 
            return level_data 
        else: 
            return None
    def check_answer(self, user_choice, correct_answer): 
        if user_choice == correct_answer: 
            self.score += 1 
            return True
        return False 
game = AnimalGame() 
level = game.get_next_level()
print(f"Level {level['id']}: What is this?") 
print(f"Image: {level['image_url']}") 
print(f"Options: {',, '.join(level['options'])}") 
choice = "TIger" 
if game.check_answer(choice, level['animal_name']): 
                       
     print("Correct! +1 Star")