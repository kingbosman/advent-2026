def assertEqual(input1, input2) -> None:
    if input1 != input2:
        raise ValueError(f"Expecting {input1} to be {input2}")
