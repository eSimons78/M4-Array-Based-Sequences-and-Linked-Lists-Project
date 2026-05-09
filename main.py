from split_evens_odds import SplitEvensOdds


def main():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 15, 14, 13, 12, 11, 10, 9]

    original_list = SplitEvensOdds()
    original_list.build_list_forward(numbers)

    original_list.display()

    evens_list, odds_list = original_list.split_evens_odds()

    evens_list.display()
    odds_list.display()
    original_list.display()


if __name__ == "__main__":
    main()