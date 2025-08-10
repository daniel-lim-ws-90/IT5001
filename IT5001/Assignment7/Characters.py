from random  import randint
from Team import *

printActionDescription = True

def dprint(s):
    if printActionDescription:
        print(s)

#Constants for Mage Type        
manaCost = 20
manaRecovery = 30


class Character(object):
    def __init__(self):
        self.name = ''
        self.maxhp = 1000
        self.hp = 1000
        self.str = 0
        self.maxmana = 0
        self.mana = 0
        self.cost = 9999999999
        self.alive = True

    def act(self,myTeam,enemy):
        return

    def gotHurt(self,damage):
        if damage >= self.hp:
            self.hp = 0
            self.alive = False
            dprint(self.name + ' died!')
        else:
            self.hp -= damage
            dprint(self.name +
                   f' hurt with remaining hp {self.hp}.')

    

class Fighter(Character):
    def __init__(self):
        super().__init__()
        self.name = 'Fighter'
        self.maxhp = 1200
        self.hp = 1200
        self.str = 100
        self.cost = 100

    def act(self,myTeam,enemy):
        target = randAlive(enemy)
        dprint(f'Hurt enemy {target} by damage {self.str}.')
        enemy[target].gotHurt(self.str)
  

class Mage(Character):

    
    def __init__(self):
        super().__init__()
        self.name = 'Mage'
        self.maxmana = 50
        self.mana = 50
        self.maxhp = 800
        self.hp = 800
        self.cost = 200
        self.int = 400

    def cast(self,myTeam,enemy):
        self.mana -= manaCost
        target = randAlive(enemy)
        dprint(f'Strike enemy {target} with spell')
        enemy[target].gotHurt(self.int)
        
    def act(self,myTeam,enemy):
        if self.mana < manaCost:
            self.mana += manaRecovery
            dprint(f'Mana recover to {self.mana}.')
        else:
            self.cast(myTeam,enemy)


class Necromancer(Mage):

    
    def __init__(self):
        super().__init__()
        self.cost = 400
        self.name = 'Necromancer'
        
        

    def act(self,myTeam,enemy):

        deadTeamMembers = []

        for i in range(len(myTeam)):

            if (myTeam[i].alive == False):

                deadTeamMembers.append(myTeam[i])

        if(len(deadTeamMembers)==0 or self.mana < 20 ):
            super().act(self,myTeam,enemy)
            return

        randNum = random.randint(0, len(deadTeamMembers)-1)
        deadTeamMembers[randNum].hp = myTeam.maxhp//2
        deadTeamMembers[randNum].alive = True
        self.manna -= 20
        dprint(f'Reving member {deadTeamMembers[randNum].name} with hp {deadTeamMembers[randNum].maxhp//2}! ')

    

    

class Berserker(Fighter):

    
    def __init__(self):
        super().__init__()
        self.cost = 200
        self.name = 'Berserker'
        

    def gotHurt(self,damage):
        
        if damage >= self.hp:
            self.hp = 0
            self.alive = False
            dprint(self.name + ' died!')
        else:
            self.hp -= damage
            dprint(self.name +
                   f' hurt with remaining hp {self.hp}.')
            if(self.hp <= (self.maxhp)//2):
                dprint(f'Beserk mode! Attack double! ')
                self.str = 2*(self.str)

    
   

class ArchMage(Character):
    
    def __init__(self):
        super().__init__()
        self.name = 'ArchMage'
        self.cost = 600


    def remainAlive(myTeam):

        count == 0

        for i in range(len(myTeam)):

            if(myTeam[i].alive == True):

                count += 1

        return count
            



    def kaboom(self,enemy):

        dprint(f'Cast KABOOOOOOM ! (Damage 800) to every enemy!')

        for i in range(len(enemy)):

            if(enemy[i].alive == True):

                enemy[i].gotHurt(2*self.int)


    def act(self,myTeam,enemy):

        if(remainAlive(myTeam) == 1 and self.mana >= 20 and self.alive == True):

            kaboom(self,enemy)

        elif(remainAlive(myTeam) > 1 and self.alive == True):

            super().act(self,myTeam,enemy)

        else:
            
            dprint(f'Mana recover to {self.mana}.')
            self.mana += manaRecovery
            
            

           

   


   
    
