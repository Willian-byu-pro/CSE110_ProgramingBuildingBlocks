#I went beyond the three recommended levels

print("You were at a summer camp, and during an exploration around the area, you spot a lit cabin and decide to investigate. As you approach the cabin, you feel a strong energy that brings you peace. Upon seeing the door, you face a dilemma: knock on the DOOR or peek through the WINDOW. ")
print()

one = input("Which do you choose DOOR or WINDOW? ").lower()
print()

 #door 
if one =="door":
 print("""With hesitant steps and almost no courage, you decide to walk to the door. 
       Standing in front of it, you give two shaky knocks. To your surprise, you watch as footsteps approach, and the door slowly opens. 
       But instead of someone, you see what appears to be mountains in the distance, as if you were observing everything from above—a breathtaking view. Realizing the other side of the door leads to another place. """)
 print()
 two1 = input("do you step INSIDE or RUN back to the camp to announce your discovery? ").lower()
 print()
 if two1 =="inside": 
    print("""As you pass through the door, your senses become confused. You are on the other side, and the view is breathtaking. The feeling of euphoria floods your mind and takes over your body. The door led you to the top of a very high hill, and as you strain to analyze the horizon, you spot a peculiar bird. But when the camouflage of the horizon fades, you realize the bird is getting bigger and bigger.  It’s enormous, with six wings, resembling an eagle but with golden feathers. The hill is so high that the same bird swoops close to you, so close that if you stretch your hand, you can touch it. In a split second, you must decide:""")
    print()
    two1a = input("CROUCH down or STRETCH out your hand? ").lower()
    print()
    if two1a =="crouch":
        print("""When you crouch, the gust of wind caused by the swoop of the enormous bird throws you toward the door right behind you. With all that wind, the door slams shut with an almost deafening bang, and you pass out.""")
        print()
        print("""When you regain consciousness, you see nothing but an empty clearing. In your mind, you knew you had experienced something as real as any other, but without the cabin, there wasn’t a shred of evidence left!""")
        print()
    if two1a =="stretch":
           print("""As you stretch out your hand, the tips of your fingers touch part of the majestic creature’s feathers. You close your eyes and savor the moment—something truly magnificent. As you take in the view, you notice a sizable village at the foot of the mountain. You must make a big decision: move forward and head TO THE VILLAGE or RETURN to the safety of the campsite.""")
           print()
           two1b = input("What will be your choice? ").lower()
           print()
           if two1b =="to the village":
              print("You begin descending the mountain toward the village—something new and exciting. It's unclear whether you've traveled to a distant part of the planet or to an entirely unknown place to humankind. Along your journey to the village, you notice that the large bird is following you. Whether it has taken a liking to you or not remains uncertain, but a connection between you and the creature seems to have formed.")
              print()
              print("You definitely notice that the creature with golden feathers is accompanying you. It begins to make a magnificent and terrifying sound, a mix between a bald eagle and a Bengal tiger, it’s hard to describe such an imposing noise. Its growl echoes through the mountain valleys, creating a thunder-like echo during a storm. Some bushes rustle, and suddenly, in front of you, a two-headed animal surprises you. You start running without thinking twice. You gain a slight advantage due to the fact that the heads of the animal are biting each other. Its body resembled a savanna hyena, the size of a horse, running with difficulty. As you look around, you notice a hole to the left, ahead of you, a tall tree high enough to give you a hope of survival, and to your right, a cliff so deep that the large river in the distance looks like a stream. In a few seconds, you must decide:")
              print()
              two1c= input("What will your choice be: the HOLE, the TREE, or the CLIFF? ").lower()
              print()
              if two1c =="hole":
                 print("You decide to jump into the hole on the left, believing you can hide there until the creature passes. As you fall, you feel the soft, dark earth beneath you, but soon realize the hole is deeper than it appears, and the air starts to feel dense and stuffy. While trying to compose yourself, you hear something crawling, but can't see what it is. Looking around, you realize the hole is actually the entrance to a narrow tunnel that leads to an underground cave filled with stalactites and stalagmites. You are trapped there, with no way back, and your only option now is to move forward, searching for an exit, but knowing you are no longer out of the creature's reach.")
              elif two1c =="tree":
                 print("""Without thinking twice, you run towards the tree, climbing quickly with your heart racing. The strong wind shakes the branches, but you manage to find a safe spot among the higher branches. When you look down, you see the creature approaching with agility, but it stops when it reaches the base of the tree, staring at you with penetrating eyes. Time passes, and eventually, the creature loses interest and moves away, but as you continue to watch, you realize that the sound of its growl wasn't an attack, but a warning. In that moment, you understand you were spared, but the creature hasn't stopped watching you. With every movement, it is nearby, waiting for the right moment to strike—or perhaps, just testing your endurance.""")
              elif two1c =="cliff":
                 print("With the creature getting closer, you decide there's no other choice but to run toward the cliff. When you reach the edge, you see the large river below, and with one last burst of courage, you leap. The sensation of falling freely is terrifying, but suddenly, a majestic shadow crosses the sky. In a split second, you crash into the creature mid-air, both of you tumbling through the sky. The creature, with its immense wings, struggles to regain control of its flight. As you both plummet, it’s a wild battle of forces, but the creature manages to stabilize itself just in time. Rather than taking you to a safe place, it continues its flight between the mountains, soaring with incredible agility. You are now held in its grip, suspended in mid-air, with no clear destination, and the creature seems to take you on a wild journey through the peaks, gliding with purpose through the skies. You're free, but your fate is uncertain, as the creature guides you through the mountains in a way you can't yet understand.")
    
              if two1b =="return":
                print("You decide that the safety of the campsite is more important than the unknown mysteries of the village below. With a heavy heart, you turn away from the breathtaking view of the golden-winged bird and the village, and head back towards the door. As you walk, you hear the sound of the wind, feeling the weight of your decision. You pass the bird once again, which is now perched on the mountain, its golden feathers catching the last rays of the setting sun. It watches you closely, but doesn’t seem angry. In fact, you feel like it's acknowledging your choice. When you reach the door, you step back through it and find yourself in the same clearing where you began your journey. The cabin is gone, replaced by the serene beauty of the peaceful forest around you. The memories of what you saw on the other side remain vivid in your mind, like a dream that you can’t shake off. As you make your way back to the campsite, you realize that you’ve learned something about yourself. You chose safety over adventure, a decision that many would call wise, but in your heart, you know that it’s okay to be cautious. Maybe the village, and the strange bird, will always be there for another time. But for now, you find comfort in knowing that your journey was still full of wonder, even if it was not the path you first imagined. You return to the campsite, sharing your experience with the others. They listen in awe, but when they look towards the cabin, all they see is a simple, quiet glade. The mystery of the cabin, the bird, and the village might remain unsolved—but your adventure has just begun in another form, one of choice, reflection, and self-discovery.")

    elif two1 =="run":
       print("You run back to the campsite, announce everything that had happened, and everyone follows you to the place where you said the cabin was located. However, there is only a clearing with nothing but the emptiness of a beautiful glade.")
    
   
print()
#window 
if one =="window":
    print("Sneaking quietly, you climb onto a bush and try to peek through the window. However, in your attempt, you trip over a flower pot, causing a mess. Suddenly, you hear footsteps approaching. ")
    print()
    two2 = input("Do you HIDE in the bush or RUN into the forest? ").lower()
    print()
    if two2 =="hide":
      print("Crouched in the bush, you observe as the door opens, and a being as curious as its appearance emerges. Its appearance resembles a human form, but when you look at its legs, a surprise: it has hooves and fur, but you still can’t believe it. The creature seems to have a special affection for the plant that was in the pot, appearing disappointed by the apparent accident with it. It turns, walks to the door, and looks over its shoulder, as if it knows you are there watching. When the door closes, all the splendor of the cabin fades, and the feeling of ecstasy vanishes as well. Suddenly, the cabin is just like any other, as if it has been abandoned for a long time.")




else:
      print("Please, answer one of the words in uppercase.")