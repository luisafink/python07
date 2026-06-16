from ex0 import AquaFactory, FlameFactory
from ex0.factories import CreatureFactory

from ex1 import (
    HealingCreatureFactory,
    TransformCreatureFactory,
)

from ex2 import (
    AggressiveStrategy,
    BattleStrategy,
    DefensiveStrategy,
    InvalidStrategyError,
    NormalStrategy,
)


Opponent = tuple[CreatureFactory, BattleStrategy]


def battle(opponents: list[Opponent]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    creatures = []

    for factory, strategy in opponents:
        creatures.append(
            (
                factory.create_base(),
                strategy,
            )
        )

    try:
        for i in range(len(creatures)):
            for j in range(i + 1, len(creatures)):
                first_creature, first_strategy = creatures[i]
                second_creature, second_strategy = creatures[j]

                print("* Battle *")
                print(first_creature.describe())
                print("vs.")
                print(second_creature.describe())
                print("now fight!")

                for action in first_strategy.act(first_creature):
                    print(action)

                for action in second_strategy.act(second_creature):
                    print(action)

    except InvalidStrategyError as error:
        print(
            f"Battle error, aborting tournament: {error}"
        )


def main() -> None:
    normal = NormalStrategy()
    defensive = DefensiveStrategy()
    aggressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    print(
        "[ (Flameling+Normal), (Healing+Defensive) ]"
    )

    battle(
        [
            (FlameFactory(), normal),
            (HealingCreatureFactory(), defensive),
        ]
    )

    print()
    print("Tournament 1 (error)")
    print(
        "[ (Flameling+Aggressive), (Healing+Defensive) ]"
    )

    battle(
        [
            (FlameFactory(), aggressive),
            (HealingCreatureFactory(), defensive),
        ]
    )

    print()
    print("Tournament 2 (multiple)")
    print(
        "[ (Aquabub+Normal), "
        "(Healing+Defensive), "
        "(Transform+Aggressive) ]"
    )

    battle(
        [
            (AquaFactory(), normal),
            (HealingCreatureFactory(), defensive),
            (TransformCreatureFactory(), aggressive),
        ]
    )


if __name__ == "__main__":
    main()