def parse_input(input_text):
  with open(input_text) as my_file:
      array_of_strings = my_file.read().splitlines() 
  return array_of_strings


def part1(input_text, program):
  # put data into a list
  # traverse the list looking for the next symbol; get overall count; START AT A RED
  # doesn't look like a guaranteed pattern
  # idea: loop through and all all items to a map with indexes as numbers, then grab current index and next index and add; update current index.
  location_map = {}

  instructions = parse_input(input_text)[0]

  # setup map
  for index, instruction in enumerate(instructions):
    if instruction in location_map.keys():
      # already in map, append
      location_map[instruction].append(index)
    else:
      location_map[instruction] = [index]

  # find the first red location
  current_location = location_map["r"][0]
  move_count = current_location

  # now loop through program
  program_arr = list(program)
  for waypoint_letter in program_arr:
    # get the array for that letter
    letter_arr = location_map[waypoint_letter]
    # find the number immediately after current index
    for letter_location in letter_arr:
      if letter_location > current_location:
        current_location = letter_location
        move_count = letter_location
        break

  return move_count


def part2(input_text, program):
  # put data into a list
  # traverse the list looking for the next symbol; get overall count; START AT A RED
  # doesn't look like a guaranteed pattern
  # idea: loop through and all all items to a map with indexes as numbers, then grab current index and next index and add; update current index.
  location_map = {}

  instructions = parse_input(input_text)[0]

  # setup map
  for index, instruction in enumerate(instructions):
    if instruction in location_map.keys():
      # already in map, append
      location_map[instruction].append(index)
    else:
      location_map[instruction] = [index]

  # find the first red location
  current_location = location_map["r"][0]
  move_count = current_location

  # but first! starting with r, group these together roygbv order. so rybryb becomes rrbbyy
  # actually more complicated; want duplicates FIRST then order by duplicate; always r first since we start at a red waypoint
  # then duplicates in this order, then singles in this order
  # wait its actually just a reversed order with r still in front
  roygbv_order = {
    'r': 0,
    'o': 5,
    'y': 4,
    'g': 3,
    'b': 2,
    'v': 1,
  }

  program_arr = list(program)
  program_arr.sort(key=lambda val: roygbv_order[val])

  for waypoint_letter in program_arr:
    # get the array for that letter
    letter_arr = location_map[waypoint_letter]
    # find the number immediately after current index
    for letter_location in letter_arr:
      if letter_location > current_location:
        current_location = letter_location
        move_count = letter_location
        break

  return move_count