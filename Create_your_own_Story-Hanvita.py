# Begin by asking the user to enter their name.
name = input("Enter your name: ")
print() # Include an extra print() functions when appropriate
        # to create spacing in your text output.

print("Hello " + name + ", You are the heir to the throne of a big kingdom. But you are contreversial, some people hate you, and some love you. You and your brother are twins and are fighting for the throne. Since you guys are twins, you guys are both the heir. So your father decided to do a voting system. But your brother is on track to win since he is loved. You have 3 days to fix your repuation")

start = input("How will you start off your campaign? You can either give to the poor or give to the rich. (Poor or Rich): ")

if start == "poor":
    print("The poor love you, but they don't have much voting power in the kingdom. So even though most of the poor are going to vote for you, it doesn't make a difference. Day 2. To fix this, you decide to go to a noble party.")
    poorlove = input("How will you fix your reputation with the rich at the party? Will you bring them gifts or make a speech? (Gift or Speech): ")
    if poorlove == "gift":
        print("The rich are enraged! They think you think low of them and that they need charity. Your more on track to lose now. Day 3.")
        shucks = input("Do you apologize to the rich or stay silent? (Apologize or Silent): ")
        if shucks == "apologize":
            print("Some people accept your apology, and others don't. The day of the voting comes. You lost. Almost all of the poor vote for you, but many nobles dont. (ending 1/8)")
            print("YOU LOSE!")
        elif shucks == "silent":
            print("the rich still hate you, and they think your stubborn and rude for not apologizing. The day of the voting comes. You lose. No nobles vote for you, however all the poor voted for you. (Ending 2/8)")
            print("YOU LOSE!")
    elif poorlove == "speech":
        print("The rich are delighted by your moving speech! You've won a lot of them over. Day 3.")
        yay = input("What should you do? Do you think your done with your campaign or do you want to host a party to solidify your place? (Stop or Party): ")
        if yay == "party":
            print("Most of the nobles attend. And they love the party! The day of the voting comes, and you've successfully won over the entire kingdom! You win! all the nobles and poor people vote for you! (Ending 3/8)")
            print("YOU WIN!")
        elif yay == "stop":
            print("The nobles still love you, but your brother hosts a huge campaign that wins over most of the nobles again! The day of the voting comes, and you lose to your brother. Most of the Nobles voted for him because of his last minute party. (Ending 4/8)")
            print("YOU LOSE!")
elif start == "rich":
    print("The nobles are harder to win over, since they already are biased against you. You try and host a huge buffet, but many nobles don't show up.")
    help = input("How will you win them over? You can either lower their taxes or give them gifts. (taxes or gift): ")
    if help == "taxes":
        print("The nobles don't even notice the lower taxes. They are still strictly against you. Day 3.")
        uhoh = input("What do you do now? Should you keep trying to win the nobles over or move on to the poor? (rich or poor): ")
        if uhoh == "poor":
            print("On the last day, you switch to advertising to the poor. You give them money and help them. They actually love you, but your brother already won most of them over. The day of the voting arrives, You lose. (Ending 5/8)")
            print("YOU LOSE!")
        elif uhoh == "rich":
            print("You still want to win over the rich, but they already don't like you. The day of the voting arrives, you lose. Your brother gets most of the votes from both the rich and the poor since you never focused on them. (Ending 6/8)")
            print("YOU LOSE!")
    elif help == "gift":
        print("The nobles actually love the gifts! You've won some of them over! Day 3.")
        lols = input("Now, do you want to switch gears to the poor? (Yes or No): ")
        if lols == "yes":
            print("You start helping the poor as well, but as you are focusing on the poor, your brother does a huge stunt and wins over the rich! And the rich have more voting power. The day of voting arrives, and all the nobles vote for your brother. Even though the poor vote for you, you still lose. (Ending 7/8)")
            print("YOU LOSE!")
        elif lols == "no":
            print("You continue focusing on the rich, and your brother attempts a huge stunt, but because of your consistent effort, the rich still prefer you. The day of voting arrives, and you win! All the nobles vote you.")
            print("YOU WIN!")