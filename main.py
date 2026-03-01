# DO NOT modify or add any import statements
from support import *
from display import HearthView


# Name: Adin
# Student Number: 49690316
# Favorite Building: Andrew Liveris
# -----------------------------------------------------------------------------

# Define your classes and functions here

# Task 1
class Card():
    """
    Card is an abstract class from which all instantiated types of card
    inherit. This class provides default card behavior, which can be inherited
    or overridden by specific types of cards. All cards have a name,
    description, cost and effect. A card’s effect is a dictionary mapping
    strings to integers, where the string represents the type of effect and the
    integer represents the strength of the effect. Cards can be considered
    permanent, but are not by default. Each type of card is represented by a
    symbol, typically a single character. Abstract cards have no effects, have
    1 cost, and are represented by the symbol C.
    """

    def __init__(self, **kwargs) -> None:
        """
        Instantiates a new card.
        """
        self.name = CARD_NAME
        self.desc = CARD_DESC
        self.symbol = CARD_SYMBOL
        self.cost = 1
        self.permanence = False
        self.effect = {}

    def __str__(self) -> str:
        """
        Returns the name and description of this card.
        """
        return (f"{self.name}: {self.desc}")

    def __repr__(self) -> str:
        """
        Returns a string which could be copied and pasted
        into a REPL to construct a new instance identical to self.
        """
        return f"{self.__class__.__name__}()"

    def get_symbol(self) -> str:
        """
        Returns the symbol representing this card.
        """
        return self.symbol

    def get_name(self) -> str:
        """
        Returns the name of this card.
        """
        return self.name

    def get_cost(self) -> int:
        """
        Returns the cost of this card.
        """
        return self.cost

    def get_effect(self) -> dict[str, int]:
        """
        Returns this card’s effect.
        """
        return self.effect

    def is_permanent(self) -> bool:
        """
        Returns if this card is permanent or not.
        """
        return self.permanence


# Task 2
class Shield(Card):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.name = SHIELD_NAME
        self.desc = SHIELD_DESC
        self.symbol = SHIELD_SYMBOL
        self.effect = {'shield': 5}

    def apply(self, target: 'Entity'):
        """
        Applies the Shield effect to the given target.
        The target may be a hero or a minion.
        """
        target.apply_shield(self.effect['shield'])


# Task 3
class Heal(Card):
    """
    Heal is a card that applies 2 heal to a target entity.
    Heal cards cost 2, and are represented by the symbol H.
    """

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.name = HEAL_NAME
        self.desc = HEAL_DESC
        self.symbol = HEAL_SYMBOL
        self.cost = 2
        self.effect = {'health': 2}

    def apply(self, target: 'Entity'):
        """
        Applies the Heal effect to the given target.
        The target may be a hero or a minion.
        """
        target.apply_health(self.effect['health'])


# Task 4
class Fireball(Card):
    """
    Fireball is a card that applies 3 damage to a target entity.
    Fireball cards apply 1 point of additional damage for each turn
    they have spent in a hero’s hand. Fireball cards cost 3. These
    cards are not represented by a single letter, but instead their
    symbol is the integer number of turns they have spent in hand.

    """

    def __init__(self, turns_in_hand: int) -> None:
        """
        Initialise a new Fireball instance, with the given
        number of turns spent in hand.
        """
        super().__init__()
        self.name = FIREBALL_NAME
        self.desc = FIREBALL_DESC
        self.symbol = turns_in_hand
        self.turns_in_hand = turns_in_hand
        self.cost = 3
        self.permanence = False
        self.effect = {'damage': 3 + self.turns_in_hand}

    def __str__(self) -> str:
        return (
            f"{self.name}: {self.desc} "
            f"Currently dealing {3 + self.turns_in_hand} damage."
        )

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.turns_in_hand})"

    def get_symbol(self) -> str:
        """
        Returns the number of turns spent in hand
        """
        return str(self.turns_in_hand)

    def increment_turn(self):
        """
        Register another turn spent in a hero’s hand.
        """
        self.turns_in_hand += 1
        str(self.turns_in_hand)
        self.effect = {'damage': 3 + self.turns_in_hand}

    def apply(self, target: 'Entity'):
        """
        Applies the Fireball effect to the given target.
        The target may be a hero or a minion.
        """
        target.apply_damage(self.effect['damage'])


# Task 5
class CardDeck():
    """
    CardDeck represents an ordered deck of cards.
    Cards are drawn from the top of a deck, and added to the bottom.
    """

    def __init__(self, cards: list[Card]):
        """
        Initialise a deck of cards containing the given cards.
        Cards are provided in order, with the first card in the
        list being the topmost card of the deck, and the last card
        in the list being the bottom most card of the deck.
        """
        self.cards = cards

    def __str__(self) -> str:
        """
        Returns a comma separated list of the symbols
        representing each card in the deck. Symbols
        should appear in order, from top to bottom.
        """
        symbols = []
        for card in self.cards:
            symbol = card.get_symbol()
            symbols.append(symbol)
        return ",".join(symbols)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.cards})"

    def is_empty(self) -> bool:
        """
        Returns if this CardDeck is empty or not.
        """
        if len(self.cards) == 0:
            return True
        else:
            return False

    def remaining_count(self) -> int:
        """
        Returns how many cards are currently in this CardDeck
        """
        return len(self.cards)

    def draw_cards(self, num: int) -> list[Card]:
        """
        Draws the specified number of cards from the top of the deck
        and returns them. Cards should be returned in the order they are
        drawn. If there are not enough cards remaining in the deck, as many
        cards as possible should be drawn.
        """
        drawn = []
        for n in range(min(num, len(self.cards))):
            card = self.cards.pop(0)
            drawn.append(card)
        return drawn

    def add_card(self, card: Card):
        """
        Adds the given card to the bottom of the deck.
        """
        self.cards.append(card)


# Task 6
class Entity():
    """
    Entity is an abstract class from which all instantiated types of
    entity inherit. This class provides default entity behavior, which
    can be inherited or overridden by specific types of entities.
    Each entity has a health and shield value, and are alive if
    and only if their health value is above 0.
    """

    def __init__(self, health: int, shield: int):
        """
        Initialise a new entity with the given health and shield value.
        """
        self.health = health
        self.shield = shield

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.health}, {self.shield})"

    def __str__(self) -> str:
        return f"{self.health},{self.shield}"

    def get_health(self) -> int:
        """
        Returns this entity’s health.
        """
        return self.health

    def get_shield(self) -> int:
        """
        Returns this entity’s shield.
        """
        return self.shield

    def apply_shield(self, shield: int):
        """
        Applies the given amount of shield
        """
        self.shield += shield

    def apply_health(self, health: int):
        """
        Applies the given amount of health
        """
        self.health += health

    def apply_damage(self, damage: int):
        """
        Applies the given amount of damage as per Table 1. This function does
        not allow the entity’s health to drop below 0. Any damage exceeding
        the amount required to reduce the entity’s health to 0 should be
        discarded.

        Damage details: For each point of damage, the opponent’s shield
        is reduced by 1. If the opponent’s shield is reduced to 0 and there
        is still damage remaining, the opponent’s health is reduced by the
        remaining amount.
        """
        if damage <= self.shield:
            self.shield -= damage
        else:
            damage -= self.shield
            self.shield = 0
            self.health = max(0, self.health - damage)

    def is_alive(self) -> bool:
        """
        Returns if this entity is alive or not.
        """
        if self.health > 0:
            return True
        else:
            return False


# Task 7
class Hero(Entity):
    def __init__(
            self,
            health: int,
            shield: int,
            max_energy: int,
            deck: CardDeck,
            hand: list[Card]
    ):
        super().__init__(health, shield)
        self.health = health
        self.shield = shield
        self.energy_capacity = max_energy
        self.energy = max_energy
        self.deck = deck
        self.hand = hand

    def __repr__(self) -> str:
        return (f"{self.__class__.__name__}({self.health}, "
                f"{self.shield}, {self.energy_capacity}, "
                f"{repr(self.deck)}, {repr(self.hand)})")

    def __str__(self) -> str:
        hand_symbols_empty = []
        for card in self.hand:
            # creates a str() method for the hand
            symbol = card.get_symbol()
            hand_symbols_empty.append(symbol)
        hand_symbols = ",".join(hand_symbols_empty)
        return (f"{self.health},{self.shield},{self.energy_capacity};"
                f"{str(self.deck)};{hand_symbols}")

    def get_energy(self) -> int:
        """
        Returns this hero’s current energy level.
        """
        return self.energy

    def spend_energy(self, energy: int) -> bool:
        """
        Attempts to spend the specified amount of this hero’s energy.
        If this hero does not have sufficient energy, then nothing
        happens. Returns whether the energy was spent or not.
        """
        if self.energy >= energy:
            self.energy -= energy
            return True
        else:
            return False

    def get_max_energy(self) -> int:
        """
        Returns this hero’s energy capacity.
        """
        return self.energy_capacity

    def get_deck(self) -> CardDeck:
        """
        Returns this hero’s deck.
        """
        return self.deck

    def get_hand(self) -> list[Card]:
        """
        Returns this hero’s hand.
        """
        return self.hand

    def new_turn(self):
        """
        Registers a new turn of all fireball cards in this
        hero’s hand, draws from their deck into their hand,
        expands their energy capacity by 1, and refills their
        energy level
        """

        for card in self.hand:
            if isinstance(card, Fireball):
                card.increment_turn()
                # Increasing fireball damage

        cards_needed = 5 - len(self.hand)
        if cards_needed > 0:
            self.hand.extend(self.deck.draw_cards(cards_needed))
            # Drawing cards into hand from deck

        self.energy_capacity += 1
        self.energy = self.energy_capacity
        # Increasing energy capacity and refilling energy

    def is_alive(self) -> bool:
        """
        Returns True if and only if hero's deck isn't empty and
        hero's healthy isn't empty. Otherwise return False.
        """
        if self.health > 0 and self.deck.is_empty() == False:
            return True
        else:
            return False


# Task 8
class Minion(Card, Entity):
    """
    Minion is an abstract class from which all instantiated types
    of minion inherit. This class provides default minion behavior,
    which can be inherited or overridden by specific types of minions.
    Minions are a special type of Card that also inherits from Entity.
    Its __init__ method takes in the arguments of the Entity class.

    """

    def __init__(self, health: int, shield: int) -> None:
        """
        Instantiate a new Minion with the specified health and shield value.
        All minions are permanent cards. Generic Minions have cost 2, no
        effect, and are represented by the symbol M.
        A minion has the capacity to select its own target entity out of a
        given set. Generic minions ignore all given entities, and returns
        itself.
        """
        self.name = MINION_NAME
        self.desc = MINION_DESC
        self.symbol = MINION_SYMBOL
        self.health = health
        self.shield = shield
        self.cost = 2
        self.permanence = True
        self.effect = {}

    def __str__(self) -> str:
        return f"{self.name}: {self.desc}"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.health}, {self.shield})"

    def choose_target(self, ally_hero: Entity, enemy_hero: Entity,
                      ally_minions: list[Entity],
                      enemy_minions: list[Entity]) -> Entity:
        """
        Select this minion’s target out of the given entities.
        Note that here, the allied hero and minions will be those
        friendly to this minion, not necessarily to the player. This
        logic extends to the specified enemy hero and minions. minions
        should be provided in the order they appear in their respective
        minion slots, from left to right. The default minion simply targets
        itself.
        """
        return self

    def create_minion(self) -> 'Minion':
        """
        Transforms minion into a minion with 1 health/0 shield.
        """

        if self.get_shield() > 0:
            self.apply_damage(self.get_shield())

        if self.get_health() > 1:
            self.apply_damage(self.get_health() - 1)

        return self


# Task 9
class Wyrm(Minion):
    """
    A Wyrm is a minion that has 2 cost, is represented by the symbol W,
    and whose effect is to apply 1 heal and 1 shield.
    """

    def __init__(self, health: int, shield: int):
        super().__init__(health, shield)
        self.name = WYRM_NAME
        self.desc = WYRM_DESC
        self.symbol = WYRM_SYMBOL
        self.effect = {'health': 1, 'shield': 1}

    def choose_target(self, ally_hero: Entity, enemy_hero: Entity,
                      ally_minions: list[Entity],
                      enemy_minions: list[Entity]) -> Entity:

        """
        Selects a target entity for the wyrm. When selecting a target
        entity, a Wyrm will choose the allied entity with the lowest health.

        If multiple entities have the lowest health, if one of the tied
        entities is the allied hero, the allied hero should be selected.
        Otherwise, the leftmost tied minion should be selected.
        """

        allies = [ally_hero] + ally_minions
        # Builds an ordered list with hero leftmost, then minions

        lowest_health = min(ally.get_health() for ally in allies)

        for ally in allies:
            if ally.get_health() == lowest_health:
                return ally
            # Iterates through list and returns first ally with lowest health.
            # Since hero is leftmost in the list, it is selected when one of
            # the tied entities in the allied hero. Otherwise, the left to
            # right nature of iteration ensures leftmost ally is selected

    def apply(self, ally_hero: Entity, enemy_hero: Entity,
              ally_minions: list[Entity], enemy_minions: list[Entity]) -> None:
        """
        Applies 1 health and 1 shield to selected target
        """

        target = self.choose_target(
            ally_hero, enemy_hero, ally_minions, enemy_minions
        )

        target.apply_health(1)
        target.apply_shield(1)


# Task 10
class Raptor(Minion):
    """
    A Raptor is a minion that has 2 cost, is represented by
    the symbol R, and whose effect is to apply damage equal to its health.
    """

    def __init__(self, health: int, shield: int):
        super().__init__(health, shield)
        self.name = RAPTOR_NAME
        self.desc = RAPTOR_DESC
        self.symbol = RAPTOR_SYMBOL
        self.effect = {'damage': self.health}

    def get_effect(self) -> dict[str, int]:
        return self.effect

    def choose_target(self, ally_hero: Entity, enemy_hero: Entity,
                      ally_minions: list[Entity],
                      enemy_minions: list[Entity]) -> Entity:
        """
        When selecting a target entity, a Raptor will choose the
        enemy minion with the highest health. If there is no such
        minion, it will select the enemy hero.

        If multiple minions have the highest health,
        the leftmost tied minion should be selected.
        """

        enemies = enemy_minions

        if enemies != []:
            highest_health = max(enemy.get_health() for enemy in enemies)
            for enemy in enemies:
                if enemy.get_health() == highest_health:
                    return enemy
                    # Iterates through list and returns first minion with
                    # with highest health

        else:
            return enemy_hero
            # If highest health doesn't belong to a minion, automatically target
            # the opponent hero

    def apply(self, ally_hero: Entity, enemy_hero: Entity,
              ally_minions: list[Entity], enemy_minions: list[Entity]) -> None:
        """
        Applies damage to targeted entity, damage equal to the health
        of the raptor.
        """
        target = self.choose_target(
            ally_hero, enemy_hero, ally_minions, enemy_minions
        )
        damage_amount = self.health
        target.apply_damage(damage_amount)


class HearthModel():
    """
    HearthModel models the logical state of a game of Hearthstone.

    Here, active minions are those minions currently existing within
    a minion slot. Both the player and their opponent have a maximum
    of 5 minion slots. Minion slots are filled out from left to right.
    If a minion is to be placed and all respective minion slots are
    full, the minion in the leftmost minion slot is removed from the game,
    and all minions in remaining slots are moved one slot left before the
    new minion is placed.

    Within this model, the enemy hero follows the following logic:
        When the enemy hero takes a turn, it attempts to play each card
        in its hand in order. Whenever it successfully plays a card, it
        begins trying cards from the beginning of its hand again. If the
        enemy plays a card that includes a damage effect, it always targets
        the player’s hero. Otherwise it targets itself.
    """

    def __init__(self, player: Hero, active_player_minions: list[Minion],
                 enemy: Hero, active_enemy_minions: list[Minion]) -> None:
        """
        Instantiates a new HearthModel using the given player, enemy, and
        their respective active minions. Each respective list of minions is
        given in the order they appear in their corresponding minion slots,
        from left to right.
        """
        self.player = player
        self.active_player_minions = active_player_minions
        self.enemy = enemy
        self.active_enemy_minions = active_enemy_minions

    def __str__(self) -> str:
        """
        Returns the following in order, separated by the pipe character (|):
        The string representation of the player’s hero; a semicolon separated
        list of the players active minions (symbol, health, and shield,
        comma separated); the string representation of the enemy hero; and a
        semicolon separated list of the active enemy minions (symbol, health,
        and shield, comma separated).
        """

        def minion_formatting(minions: list[Minion]) -> str:
            return ';'.join(
                f"{minion.symbol},{minion.health},{minion.shield}"
                for minion in minions)

        player_hero = str(self.player)
        player_minions = minion_formatting(self.active_player_minions)
        enemy_hero = str(self.enemy)
        enemy_minions = minion_formatting(self.active_enemy_minions)

        return f"{player_hero}|{player_minions}|{enemy_hero}|{enemy_minions}"

    def __repr__(self) -> str:

        return (f"{self.__class__.__name__}("
                f"{repr(self.player)}, "
                f"{repr(self.active_player_minions)}, "
                f"{repr(self.enemy)}, "
                f"{repr(self.active_enemy_minions)})")

    def get_player(self) -> Hero:
        """
        Return this model’s player hero instance.
        """
        return self.player

    def get_enemy(self) -> Hero:
        """
        Return this model’s enemy hero instance.
        """
        return self.enemy

    def get_player_minions(self) -> list[Minion]:
        """
        Return the player’s active minions. Minions
        should appear in order from leftmost minion slot
        to rightmost minion slot.
        """
        return self.active_player_minions

    def get_enemy_minions(self) -> list[Minion]:
        """
        Return the enemy’s active minions. Minions
        should appear in order from leftmost minion
        slot to rightmost minion slot.
        """
        return self.active_enemy_minions

    def has_won(self) -> bool:
        """
        Return true if and only if the player has won the
        game as per the Gameplay section:
            The player wins, when their hero is not defeated,
            and their opponents hero is defeated.
        """
        if self.player.is_alive() == True and self.enemy.is_alive() == False:
            return True
        else:
            return False

    def has_lost(self) -> bool:
        """
        Return true if and only if the player has lost the
        game as per the Gameplay section:
            The player loses, when their hero is defeated.
        """
        if self.player.is_alive() == False:
            return True
        else:
            return False

    def play_card(self, card: Card, target: Entity) -> bool:
        """
        Attempts to play the specified card on the player’s behalf.
        Returns whether the card was successfully played or not. The
        target argument will be ignored if the specified card is permanent.
        If a minion is defeated, it should be removed from the game, and
        any remaining minions within the respective minion slots should
        be moved one slot left if able.
        """
        if card in self.player.get_hand():
            # Decides who's turn it is based on what hand card is
            # being drawn from
            who = self.player
            hand = self.player.get_hand()
            is_player = True
            minions = self.active_player_minions
            enemy_minions = self.active_enemy_minions
        elif card in self.enemy.get_hand():
            who = self.enemy
            hand = self.enemy.get_hand()
            is_player = False
            minions = self.active_enemy_minions
            enemy_minions = self.active_player_minions

        else:
            return False

        available_energy = who.get_energy()
        card_energy_cost = card.get_cost()

        # Enough energy to play the card
        if card_energy_cost <= available_energy:
            # Removes card from hand, as it is capable of being played
            hand.remove(card)
            who.spend_energy(card_energy_cost)

            if card.is_permanent():
                # Remove leftmost minion from minion list if slots are occupied
                if len(minions) == 5:
                    minions.pop(0)

                minions.append(card)
                return True

            elif not card.is_permanent():
                # Card is either heal, shield or fireball, apply respective
                # effect to target
                card.apply(target)

                # Removes minion from game if killed
                if isinstance(target, Minion) and not target.is_alive():
                    # Checks that card being removed is in opponent's minions
                    if target in enemy_minions:
                        enemy_minions.remove(target)

                return True

        else:
            # not enough energy to play card
            return False

    def discard_card(self, card: Card):
        """
        Removes a card in the player's hand and adds it to
        the bottom of their deck.
        """
        hand = self.player.get_hand()
        if card in hand:
            hand.remove(card)
        deck = self.player.get_deck()
        deck.add_card(card)

    def end_turn(self) -> list[str]:
        """
        Follows the instructions for the end turn command
        in Table 2, excluding the last instruction (saving the game to
        autosave.txt).

        Each of the player’s minions select a target and apply their effects
        to it. The enemy hero then (in order): Registers another turn on every
        Fireball card in their hand, draws from the top of their deck until
        their hand is full, Increases their energy capacity by 1, sets their
        energy level to their energy capacity. If the enemy hero is defeated,
        nothing more happens. Otherwise, the enemy hero then selects cards and
        plays them (The player will be informed what cards were played next
        time the display is updated). Each of the enemy’s minions then select
        a target and apply their effects to it. Finally, the player (in order):
        Registers another turn on each Fireball card in their hand, draws from
        the top of their deck until their hand is full, increases their energy
        capacity by 1, and sets their energy level to their energy capacity.

        Returns a list of names of the cards played by the enemy hero
        (in order).
        """
        # Step 1: Each minion chooses target and applies effect

        my_minions = self.active_player_minions
        opponent_minions = self.active_enemy_minions

        for minion in my_minions:
            minion.apply(
                self.player,
                self.enemy,
                my_minions,
                opponent_minions
            )
            self.active_enemy_minions = [
                m for m in self.active_enemy_minions
                if m.is_alive()
            ]
            opponent_minions = self.active_enemy_minions

        # Step 2: Enemy hero registers new turn

        self.enemy.new_turn()

        if self.enemy.get_deck().is_empty():
            # Ensures deck isn't empty, otherwise end game, return empty list
            return []

        enemy_hand = self.enemy.get_hand()
        accum = []

        i = 0
        while i < len(enemy_hand):
            card = enemy_hand[i]
            if isinstance(card, (Shield, Heal)):
                # Heals opponent's cards
                target = self.enemy

            elif isinstance(card, Fireball):
                # Damages our cards
                target = self.player

            elif isinstance(card, Minion):
                # Dummy target as minion attacks don't require a target
                target = self.enemy

            if self.play_card(card, target):
                # If card can be played, play it and add to list
                accum.append(card.get_name())
                i = 0

            else:
                i += 1

        for minion in opponent_minions:
            minion.apply(
                self.enemy,
                self.player,
                opponent_minions,
                my_minions
            )
            self.active_player_minions = [
                m for m in self.active_player_minions if m.is_alive()
            ]

            my_minions = self.active_player_minions

        # Step 3: Player again registers new turn

        self.player.new_turn()

        return accum


class Hearthstone():
    """
    Hearthstone() is the controller class for the overall game.
    The controller is responsible for creating and maintaining instances
    of the model and view classes, handling player input, and facilitating
    communication between the model and view classes.

    When loading a game state from a file, it is expected that the first
    line of the file contains the string representation of a HearthModel.
    Any content after the first line of a file should be ignored when
    loading a game state from it.
    """

    def __init__(self, file: str):
        """
        Instantiates the controller. Creates view and model instances.
        The model should be instantiated with the game state specified
        by the data within the file with the given name. Minions that
        are not currently in a minion slot should be instantiated with
        1 health and 0 shield.

        Preconditions:
        File with specified game name exists
        File contains a valid game state
        """

        self._file = file
        self._view = HearthView()
        self.load_game(file)

    def __str__(self) -> str:
        return (f"{CONTROLLER_DESC}{self._file}")

    def __repr__(self) -> str:
        return f"Hearthstone({self._file})"

    def update_display(self, messages: list[str]):
        """
        Update the display by printing out the current game state.
        The display should contain (from top to bottom): A banner
        containing the game name; A depiction of the enemy hero,
        with (from left to right) their health (HP), shield, number
        of remaining cards, and energy level; The enemy’s minion slots
        (with minion depiction including health (HP) and shield); The
        player’s minion slots (with minion depiction including health
        (HP) and shield); The player’s current hand; A depiction of
        the player hero, with (from left to right) their health (HP),
        shield, number of remaining cards, and energy level; A list
        of messages to the player. Minions and heros are labelled with
        the character/number that should be entered to target them.
        Messages are arranges such that earlier messages in the provided
        list appear above later ones.
        """
        self._view.update(self.model.get_player(),
                          self.model.get_enemy(),
                          self.model.get_player_minions(),
                          self.model.get_enemy_minions(),
                          messages)

    def save_game(self):
        """
        Writes the string representation of this controllers HearthModel
        instance to autosave.txt. If autosave.txt does not exist, it should
        be created. If autosave.txt already has content in it, it should be
        overwritten.
        """
        with open("autosave.txt", "w") as file:
            file.write(str(self.model))

    def symbols_to_cards(self, symbols: list[str]) -> list[str]:
        """
        Converts a list of string symbols into a list of card objects
        string.
        Arguments:
            Symbols - A list of string symbols representing cards
        Returns a list of strings, each being a card object in repr form
            ex) S,3 --> Shield(), Fireball(3)
        """

        cards = []
        i = 0
        while i < len(symbols):
            symbol = symbols[i]
            if symbol == 'S':
                cards.append(Shield())
            elif symbol == 'H':
                cards.append(Heal())
            elif symbol.isdigit():
                cards.append(Fireball(int(symbol)))

            elif symbol == 'W':
                cards.append(Wyrm(1, 0))

            elif symbol == 'R':
                cards.append(Raptor(1, 0))

            i += 1

        return cards

    def parse_hero(self, text: str) -> Hero:
        """
        Parse a string representing a hero and return a Hero object

        Arguments:
            text: String in the form 'health,shield,energy;deck_symbols;
                                                            hand_symbols'.
            i.e:
            "20,0,1;S,S,H,H,0,W,S,0,S,S,S,H,0,H,W,W,W,0,S,H,S,S,0;H,S,0,S,S"

        Returns:
            A Hero instance with parsed stats, deck, and hand.
        """

        # String split into stats, deck, and hand from semicolon
        stats, deck_raw, hand_raw = text.split(";")

        # Turns all stats into integers
        health, shield, energy = map(int, stats.split(","))

        # Uses parse function from above for deck and hand
        deck = self.symbols_to_cards(deck_raw.split(","))
        hand = self.symbols_to_cards(hand_raw.split(","))

        # Returns final hero object
        return Hero(health, shield, energy, CardDeck(deck), hand)

    def parse_minions(self, minion_data: str) -> list[Minion]:
        """
        Converts a minion string like "W,1,0;R,1,0" into actual minion objects.
        """
        if not minion_data.strip():
            # Empty string
            return []

        minion_list = []
        for minion in minion_data.split(';'):
            symbol, hp, shield = minion.split(',')
            hp = int(hp)
            shield = int(shield)
            # Split along semicolon and assign health, shield, energy

            if symbol == 'W':
                minion_list.append(Wyrm(hp, shield))
            elif symbol == 'R':
                minion_list.append(Raptor(hp, shield))

        return minion_list

    def load_game(self, file: str) -> None:
        """
        Replaces the current model instance with a new one loaded
        from the data within the file with the given name. Minions
        that are not currently in a minion slot are instantiated
        with 1 health and 0 shield.
        """

        self.view = HearthView()
        # Opens files, reads first line, closes
        with open(file, "r") as f:
            first_file_line = f.readline()

        # Split into a list with 2 hero models inside, remove lagging "|"
        (
            hero_data,
            hero_minions_data,
            enemy_data,
            enemy_minions_data
        ) = first_file_line.split('|')

        player = self.parse_hero(hero_data)
        enemy = self.parse_hero(enemy_data)

        active_player_minions = self.parse_minions(hero_minions_data)
        active_enemy_minions = self.parse_minions(enemy_minions_data)
        # Assigned values for all 4 components of HearthModel, ready to assemble

        self.model = HearthModel(player, active_player_minions,
                                 enemy, active_enemy_minions)

        self._file = file

    def get_command(self) -> str:
        """
        Repeatedly prompts the user until they enter a valid command.
        Returns the first valid command entered by the user.

        Possible commands:
            1. Help
            2. Play X, where X is an integer between 1 and the
            number of cards in the player’s hand (inclusive)
            3. Discard X, where X is an integer between 1 and the
            number of cards in the player’s hand (inclusive)
            4. Load F where F is the name of a file containing a game state.
            5. End turn
        """
        base_commands = {HELP_COMMAND, END_TURN_COMMAND}
        player_hand = self.model.get_player().get_hand()
        while True:
            command = input(COMMAND_PROMPT).lower()
            command_parts = command.split()

            if command in base_commands:
                # Returns themselves in the case of 'help' or 'end turn'
                return command

            # Case where user wants to play a card
            elif (
                    len(command_parts) == 2 and
                    command_parts[0] == PLAY_COMMAND and
                    command_parts[1].isdigit()
            ):
                move_position = int(command_parts[1])
                if 1 <= move_position <= len(player_hand):
                    return command
                else:
                    self.update_display([INVALID_COMMAND])


            # Case where user wants to discard a card
            elif (
                    len(command_parts) == 2 and
                    command_parts[0] == DISCARD_COMMAND and
                    command_parts[1].isdigit()
            ):
                move_position = int(command_parts[1])
                if 1 <= move_position <= len(player_hand):
                    return command
                else:
                    self.update_display([INVALID_COMMAND])

            # Case where user wants to load F
            elif len(command_parts) == 2 and command_parts[0] == LOAD_COMMAND:
                return command

            else:
                self.update_display([INVALID_COMMAND])

    def get_target_entity(self) -> str:
        """
        Repeatedly prompts the user until they enter a
        valid entity identifier.

        Valid entity identifiers:
            PLAYER_SELECT - player hero
            ENEMY_SELECT - enemy hero

            Integer between 1 and 5 inclusive - selects minion
            in enemy slot at that position

            Integer between 6 and 10 inclusive - selects minion
            in player slot at the position given by subtracting
            5 from the integer

        Returns:
            If a hero is selected, return the hero
            If an enemy minion is selected, the zero indexed index
            of that minion in the enemy minion slots should be returned
            prepended by ENEMY_SELECT from support.py

            If an ally minion is selected, the zero indexed index of that
            minion in the ally minion slots should be returned
            prepended by PLAYER_SELECT from support.py

        Input should be case-insensitive, but the returned identifier should
        be upper-case. Whenever the user enters an invalid identifier, the
        display should be updated with the INVALID_ENTITY message from
        support.py before the user is prompted again.
        """
        while True:
            command = input(ENTITY_PROMPT).upper()
            if command == PLAYER_SELECT:  # "M"
                return PLAYER_SELECT

            elif command == ENEMY_SELECT:  # "O"
                return ENEMY_SELECT

            elif command.isdigit():
                index = int(command)
                my_minions = self.model.get_player_minions()
                enemy_minions = self.model.get_enemy_minions()

                if 1 <= index <= 5 and index - 1 < len(enemy_minions):
                    # Select enemy minion as target
                    return ENEMY_SELECT + str(index - 1)

                elif 6 <= index <= len(my_minions) + 5:
                    # Select my minion as target, accounting for index
                    # difference
                    position = index - 6
                    return PLAYER_SELECT + str(index - 6)
                else:
                    self.update_display([INVALID_ENTITY])

            else:
                # Invalid command entered
                self.update_display([INVALID_ENTITY])

    def play(self):
        """
        Conducts a game of Hearthstone from start to finish.
        The following game loop occurs:
        1. The player is repeatedly prompted to enter a command until
        they enter a valid command. Valid commands are given in Table 2
        2. Action is taken according to the command entered by the player.
        The appropriate actions are given in Table 2
        3. The display is updated, informing the player of the results of
        their action.
        4. If the game is over, gameplay advances immediately to Step 5.
        Otherwise, gameplay returns to Step 1.
        5. The display is updated, informing the player of the game outcome
        (win or loss).
        6. The program exits gracefully.
        """
        self.load_game(self._file)
        self.update_display([WELCOME_MESSAGE])

        while not (self.model.has_won() or self.model.has_lost()):
            # The moment the player loses or wins, loop is exited
            command = self.get_command()
            command_parts = command.split()
            # Breaks command into a list, O2 -> ['O', 2]
            self.save_game()
            if command == END_TURN_COMMAND:
                # Ending turn
                enemy_played_moves = self.model.end_turn()
                opponent_played_start = [
                    f"Opponent played {i}"
                    for i in enemy_played_moves
                ]
                if not (self.model.has_won() or self.model.has_lost()):
                    self.update_display(
                        opponent_played_start + [GAME_SAVE_MESSAGE]
                    )

            elif command == HELP_COMMAND:
                # Asking for help
                self.update_display(HELP_MESSAGES)

            elif command_parts[0] == DISCARD_COMMAND:
                # Discarding a card
                index = int(command_parts[1]) - 1
                hand = self.model.get_player().get_hand()
                while True:
                    if 0 <= index <= len(hand):
                        card = hand[index]
                        self.model.discard_card(card)
                        self.update_display([
                            DISCARD_MESSAGE + card.get_name()
                        ])
                        break
                    else:
                        self.update_display([INVALID_COMMAND])

            elif command_parts[0] == PLAY_COMMAND:
                # Playing a card
                index = int(command_parts[1]) - 1
                # Subtracting 1 to account for positions being entered
                # one-indexed
                hand = self.model.get_player().get_hand()
                if 0 <= index < len(hand):
                    card = hand[index]
                    if card.is_permanent():
                        # Card is a Minion
                        successful_play = self.model.play_card(card, None)
                        # Target doesn't matter for minions
                        if successful_play:
                            self.save_game()
                            self.update_display([
                                PLAY_MESSAGE + card.get_name()
                            ])

                        else:
                            self.update_display([ENERGY_MESSAGE])

                    else:
                        # Card is a spell card
                        target_command = self.get_target_entity()
                        target = self.target_to_entity(target_command)
                        # Helper function to
                        success = self.model.play_card(card, target)
                        if success:
                            self.update_display([
                                PLAY_MESSAGE + card.get_name()
                            ])
                        else:
                            self.update_display([ENERGY_MESSAGE])

            elif command_parts[0] == LOAD_COMMAND:
                file_name = " ".join(command_parts[1:])
                try:
                    with open(file_name, "r"):
                        # Try to load the game
                        self.load_game(file_name)
                        self.update_display([
                            f"{GAME_LOAD_MESSAGE}{self._file}"
                        ])

                        continue  # Only break if loading was successful
                except FileNotFoundError:
                    self.load_game("autosave.txt")
                    # Display file not found if file doesn't exist
                    model = self.model
                    self.update_display([f"{file_name}{NO_FILE_MESSAGE}"])
                except ValueError as e:
                    self.load_game("autosave.txt")
                    model = self.model
                    self.update_display([f"{BAD_FILE_MESSAGE}{str(e)}"])

                    # Display error message file is malformed

        if self.model.has_won():
            self.update_display([WIN_MESSAGE])
        elif self.model.has_lost():
            self.update_display([LOSS_MESSAGE])

    def target_to_entity(self, target_command: str) -> Entity:
        """
        Converts a target_command string to the actual Entity object.
        Target_command format (based on get_command()):
          - "M" for player hero
          - "O" for enemy hero
          - "O" + index (0-based) for enemy minions, e.g. "O1", "O2"
          - "M" + index (0-based) for player minions, e.g. "E1", "E2"
        Preconditions:
            Assume target_command is a valid command (validity is already
            checked in get_target_entity())

        Returns the Entity object corresponding to the command
        """

        model = self.model

        if target_command == PLAYER_SELECT:
            return model.get_player()

        elif target_command == ENEMY_SELECT:
            return model.get_enemy()

        elif target_command[0] == ENEMY_SELECT:
            index = int(target_command[1:])
            return model.get_enemy_minions()[index]

        elif target_command[0] == PLAYER_SELECT:
            index = int(target_command[1:])
            return model.get_player_minions()[index]


def play_game(file: str):
    """
    1. Construct a controller instance with the given game file.
    If ValueError or FileNotFound error occurs when creating
    file, recreate controller using autosave.txt. Any errors
    raised when creating backup controller shouldn't be handled.

    2. Play a single game of Hearthstone from beginning to end (using .play())
    """
    try:
        controller = Hearthstone(file)
    except (FileNotFoundError, ValueError):
        controller = Hearthstone("autosave.txt")

    controller.play()


def main() -> None:
    """
    Calls play_game with a file name of the user's choice.
    """
    if __name__ == "__main__":
        main()



