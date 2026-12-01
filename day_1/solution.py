def parse_input(input_text):
  with open(input_text) as my_file:
      array_of_strings = my_file.read().splitlines() 
  return array_of_strings


def part1(input_text):
  # put data into a list
  # use python count to get top 3

  instructions = parse_input(input_text)
  duplicate_list = sorted(set(instructions), key=instructions.count, reverse=True)[:3]
  return int(duplicate_list[0]) * int(duplicate_list[1]) * int(duplicate_list[2])


def part2(input_text):
  # put data into a list
  # use python count to get bottom 3

  instructions = parse_input(input_text)
  duplicate_list = sorted(set(instructions), key=instructions.count)[:3]
  return int(duplicate_list[0]) * int(duplicate_list[1]) * int(duplicate_list[2])