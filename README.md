# LeetCode Solutions

A structured repository of solutions and notes for LeetCode algorithmic problems.

---

## Repository Structure

Problems are categorized by their LeetCode difficulty level:

```text
LeetCode/
├── easy/
│   ├── 13_roman_to_integer.html
│   ├── 13_roman_to_integer.md
│   ├── 13_roman_to_integer.py
│   ├── 496_next_greater_element_1.html
│   ├── 496_next_greater_element_1.md
│   ├── 496_next_greater_element_1.py
│   ├── 706_design_hashmap.html
│   ├── 706_design_hashmap.md
│   └── 706_design_hashmap.py
├── medium/
│   ├── 3_longest_substring_without_repeating_characters.html
│   ├── 3_longest_substring_without_repeating_characters.md
│   ├── 3_longest_substring_without_repeating_characters.py
│   ├── 5_longest_palindromic_substring.html
│   ├── 5_longest_palindromic_substring.md
│   ├── 5_longest_palindromic_substring.py
│   ├── 6_zigzag_conversion.html
│   ├── 6_zigzag_conversion.md
│   ├── 6_zigzag_conversion.py
│   ├── 11_container_with_most_water.html
│   ├── 11_container_with_most_water.md
│   ├── 11_container_with_most_water.py
│   ├── 15_3_sum.html
│   ├── 15_3_sum.md
│   ├── 15_3_sum.py
│   ├── 16_3sum_closest.html
│   ├── 16_3sum_closest.md
│   ├── 16_3sum_closest.py
│   ├── 17_letter_combinations_of_phone_number.html
│   ├── 17_letter_combinations_of_phone_number.md
│   ├── 17_letter_combinations_of_phone_number.py
│   ├── 18_4sum.html
│   ├── 18_4sum.md
│   ├── 18_4sum.py
│   ├── 19_remove_nth_node_from_end_of_list.html
│   ├── 19_remove_nth_node_from_end_of_list.md
│   ├── 19_remove_nth_node_from_end_of_list.py
│   ├── 22_generate_parentheses.html
│   ├── 22_generate_parentheses.md
│   ├── 22_generate_parentheses.py
│   ├── 24_swap_nodes_in_pairs.html
│   ├── 24_swap_nodes_in_pairs.md
│   ├── 24_swap_nodes_in_pairs.py
│   ├── 29_divide_two_integers.html
│   ├── 29_divide_two_integers.md
│   ├── 29_divide_two_integers.py
│   ├── 31_next_permutation.html
│   ├── 31_next_permutation.md
│   ├── 31_next_permutation.py
│   ├── 33_search_in_rotated_array.html
│   ├── 33_search_in_rotated_array.md
│   ├── 33_search_in_rotated_array.py
│   ├── 34_find_first_and_last_position_of_element_in_sorted_array.html
│   ├── 34_find_first_and_last_position_of_element_in_sorted_array.md
│   ├── 34_find_first_and_last_position_of_element_in_sorted_array.py
│   ├── 36_valid_sudoku.html
│   ├── 36_valid_sudoku.md
│   ├── 36_valid_sudoku.py
│   ├── 38_count_and_say.html
│   ├── 38_count_and_say.md
│   ├── 38_count_and_say.py
│   ├── 39_combination_sum.html
│   ├── 39_combination_sum.md
│   ├── 39_combination_sum.py
│   ├── 40_combination_sum_2.html
│   ├── 40_combination_sum_2.md
│   ├── 40_combination_sum_2.py
│   ├── 43_multiply_strings.html
│   ├── 43_multiply_strings.md
│   ├── 43_multiply_strings.py
│   ├── 45_jump_game_2.md
│   ├── 46_permutations.html
│   ├── 46_permutations.md
│   ├── 46_permutations.py
│   ├── 128_longest_consecutive_sequence.html
│   ├── 128_longest_consecutive_sequence.md
│   ├── 128_longest_consecutive_sequence.py
│   ├── 142_linked_list_cycle_2.html
│   ├── 142_linked_list_cycle_2.md
│   ├── 142_linked_list_cycle_2.py
│   ├── 143_reorder_list.html
│   ├── 143_reorder_list.md
│   ├── 143_reorder_list.py
│   ├── 146_lru_cache.html
│   ├── 146_lru_cache.md
│   ├── 146_lru_cache.py
│   ├── 155_min_stack.html
│   ├── 155_min_stack.md
│   ├── 155_min_stack.py
│   ├── 207_course_schedule.html
│   ├── 207_course_schedule.md
│   ├── 207_course_schedule.py
│   ├── 238_product_of_array_except_self.html
│   ├── 238_product_of_array_except_self.md
│   ├── 238_product_of_array_except_self.py
│   ├── 287_find_the_duplicate_number.html
│   ├── 287_find_the_duplicate_number.md
│   ├── 287_find_the_duplicate_number.py
│   ├── 503_next_greater_element_2.html
│   ├── 503_next_greater_element_2.md
│   ├── 503_next_greater_element_2.py
│   ├── 525_contiguous_array.html
│   ├── 525_contiguous_array.md
│   ├── 525_contiguous_array.py
│   ├── 542_01_matrix.html
│   ├── 542_01_matrix.md
│   ├── 542_01_matrix.py
│   ├── 560_subarray_sum_equals_k.html
│   ├── 560_subarray_sum_equals_k.md
│   ├── 560_subarray_sum_equals_k.py
│   ├── 739_daily_temperatures.html
│   ├── 739_daily_temperatures.md
│   ├── 739_daily_temperatures.py
│   ├── 974_subarray_sums_divisble_by_k.html
│   ├── 974_subarray_sums_divisble_by_k.md
│   ├── 974_subarray_sums_divisble_by_k.py
│   ├── 994_rotting_oranges.html
│   ├── 994_rotting_oranges.md
│   └── 994_rotting_oranges.py
├── hard/
│   ├── 25_reverse_nodes_in_k_group.html
│   ├── 25_reverse_nodes_in_k_group.md
│   ├── 25_reverse_nodes_in_k_group.py
│   ├── 30_substring_with_concatenation_of_all_words.html
│   ├── 30_substring_with_concatenation_of_all_words.md
│   ├── 30_substring_with_concatenation_of_all_words.py
│   ├── 42_trapping_rain_water.html
│   ├── 42_trapping_rain_water.md
│   ├── 42_trapping_rain_water.py
│   ├── 76_minimum_window_substring.html
│   ├── 76_minimum_window_substring.md
│   ├── 76_minimum_window_substring.py
│   ├── 84_largest_rectangle_in_histogram.html
│   ├── 84_largest_rectangle_in_histogram.md
│   ├── 84_largest_rectangle_in_histogram.py
│   ├── 149_max_points_on_a_line.html
│   ├── 149_max_points_on_a_line.md
│   ├── 149_max_points_on_a_line.py
│   ├── 224_basic_calculator.html
│   ├── 224_basic_calculator.md
│   ├── 224_basic_calculator.py
│   ├── 239_sliding_window_maximum.html
│   ├── 239_sliding_window_maximum.md
│   ├── 239_sliding_window_maximum.py
│   ├── 381_insert_delete_getrandom_o1.html
│   ├── 381_insert_delete_getrandom_o1.md
│   ├── 381_insert_delete_getrandom_o1.py
│   ├── 630_course_schedule_3.md
│   ├── 862_shortest_subarray_with_sum_atleast_k.html
│   ├── 862_shortest_subarray_with_sum_atleast_k.md
│   ├── 862_shortest_subarray_with_sum_atleast_k.py
│   ├── 895_maximum_frequency_stack.html
│   ├── 895_maximum_frequency_stack.md
│   ├── 895_maximum_frequency_stack.py
│   ├── 1074_number_of_submatrices_that_sum_to_target.html
│   ├── 1074_number_of_submatrices_that_sum_to_target.md
│   └── 1074_number_of_submatrices_that_sum_to_target.py
└── README.md
```

- **Markdown files (`<id>_<title>.md`)**: Problem statement, difficulty, topic tags, formatted examples, and constraints.
- **Python files (`<id>_<title>.py`)**: Clean, optimal solutions.
- **Visualization files (`<id>_<title>.html`)**: Self-contained interactive HTML visualizations showing step-by-step how each Python solution works.

---

## Guidelines & Coding Standards

1. **Casing Convention:**
   - Always follow **`camelCase`** for variable, helper function, and method names throughout the codebase, even in Python and regardless of linter/PEP 8 warnings.
2. **Indentation & Formatting:**
   - Use **4 spaces** for indentation. Avoid mixing tabs and spaces to prevent Python `TabError` exceptions.
   - Maintain clean type hints (`list[int]`, `bool`, etc.) on solution methods.
3. **File Naming:**
   - Format: `<problem_number>_<snake_case_title>.py`, `<problem_number>_<snake_case_title>.md`, and `<problem_number>_<snake_case_title>.html`
   - Example: `11_container_with_most_water.py`, `11_container_with_most_water.md`, `11_container_with_most_water.html`
4. **Markdown Documentation:**
   - Maintain the standard section headers: `# <Number>. <Title>`, `**Difficulty:**`, `**Topics:**`, `## Problem Statement`, `## Examples`, and `## Constraints`.
5. **Complexity Analysis Comments:**
   - All Python solutions should have time and space complexity mentioned for the solution code as comments.
6. **Automatic Interactive Visualizations (Required on Solution Completion):**
   - Whenever a Python solution is completed (new problem or updated implementation), automatically create or update its companion `<problem_number>_<snake_case_title>.html` visualization in the same difficulty folder and link it in the Problem Index below.
   - Each HTML file must be self-contained (inline CSS/JS, zero external dependencies so it works via `file://`), faithfully animate the **exact algorithm, data structures, and `camelCase` variables** used in the `.py` file, and include preset inputs, step-by-step playback controls (`Reset`, `Prev`, `Play/Pause`, `Next`, speed control), a live state/variable inspector, and step narration.

---

## Problem Index

| # | Title | Difficulty | Topics | Solution | Visualization | Notes |
|---|---|---|---|---|---|---|
| 3 | Longest Substring Without Repeating Characters | Medium | Hash Table, String, Sliding Window | [Python](medium/3_longest_substring_without_repeating_characters.py) | [HTML](medium/3_longest_substring_without_repeating_characters.html) | [Notes](medium/3_longest_substring_without_repeating_characters.md) |
| 5 | Longest Palindromic Substring | Medium | Two Pointers, String, Dynamic Programming | [Python](medium/5_longest_palindromic_substring.py) | [HTML](medium/5_longest_palindromic_substring.html) | [Notes](medium/5_longest_palindromic_substring.md) |
| 6 | Zigzag Conversion | Medium | String | [Python](medium/6_zigzag_conversion.py) | [HTML](medium/6_zigzag_conversion.html) | [Notes](medium/6_zigzag_conversion.md) |
| 11 | Container With Most Water | Medium | Array, Two Pointers, Greedy | [Python](medium/11_container_with_most_water.py) | [HTML](medium/11_container_with_most_water.html) | [Notes](medium/11_container_with_most_water.md) |
| 13 | Roman to Integer | Easy | Hash Table, Math, String | [Python](easy/13_roman_to_integer.py) | [HTML](easy/13_roman_to_integer.html) | [Notes](easy/13_roman_to_integer.md) |
| 15 | 3Sum | Medium | Array, Two Pointers, Sorting | [Python](medium/15_3_sum.py) | [HTML](medium/15_3_sum.html) | [Notes](medium/15_3_sum.md) |
| 16 | 3Sum Closest | Medium | Array, Two Pointers, Sorting | [Python](medium/16_3sum_closest.py) | [HTML](medium/16_3sum_closest.html) | [Notes](medium/16_3sum_closest.md) |
| 17 | Letter Combinations of a Phone Number | Medium | Hash Table, String, Backtracking | [Python](medium/17_letter_combinations_of_phone_number.py) | [HTML](medium/17_letter_combinations_of_phone_number.html) | [Notes](medium/17_letter_combinations_of_phone_number.md) |
| 18 | 4Sum | Medium | Array, Two Pointers, Sorting | [Python](medium/18_4sum.py) | [HTML](medium/18_4sum.html) | [Notes](medium/18_4sum.md) |
| 19 | Remove Nth Node From End of List | Medium | Linked List, Two Pointers | [Python](medium/19_remove_nth_node_from_end_of_list.py) | [HTML](medium/19_remove_nth_node_from_end_of_list.html) | [Notes](medium/19_remove_nth_node_from_end_of_list.md) |
| 22 | Generate Parentheses | Medium | String, Dynamic Programming, Backtracking | [Python](medium/22_generate_parentheses.py) | [HTML](medium/22_generate_parentheses.html) | [Notes](medium/22_generate_parentheses.md) |
| 24 | Swap Nodes in Pairs | Medium | Linked List, Recursion | [Python](medium/24_swap_nodes_in_pairs.py) | [HTML](medium/24_swap_nodes_in_pairs.html) | [Notes](medium/24_swap_nodes_in_pairs.md) |
| 25 | Reverse Nodes in k-Group | Hard | Linked List, Recursion | [Python](hard/25_reverse_nodes_in_k_group.py) | [HTML](hard/25_reverse_nodes_in_k_group.html) | [Notes](hard/25_reverse_nodes_in_k_group.md) |
| 29 | Divide Two Integers | Medium | Math, Bit Manipulation | [Python](medium/29_divide_two_integers.py) | [HTML](medium/29_divide_two_integers.html) | [Notes](medium/29_divide_two_integers.md) |
| 30 | Substring with Concatenation of All Words | Hard | Hash Table, String, Sliding Window | [Python](hard/30_substring_with_concatenation_of_all_words.py) | [HTML](hard/30_substring_with_concatenation_of_all_words.html) | [Notes](hard/30_substring_with_concatenation_of_all_words.md) |
| 31 | Next Permutation | Medium | Array, Two Pointers | [Python](medium/31_next_permutation.py) | [HTML](medium/31_next_permutation.html) | [Notes](medium/31_next_permutation.md) |
| 33 | Search in Rotated Sorted Array | Medium | Array, Binary Search | [Python](medium/33_search_in_rotated_array.py) | [HTML](medium/33_search_in_rotated_array.html) | [Notes](medium/33_search_in_rotated_array.md) |
| 34 | Find First and Last Position of Element in Sorted Array | Medium | Array, Binary Search | [Python](medium/34_find_first_and_last_position_of_element_in_sorted_array.py) | [HTML](medium/34_find_first_and_last_position_of_element_in_sorted_array.html) | [Notes](medium/34_find_first_and_last_position_of_element_in_sorted_array.md) |
| 36 | Valid Sudoku | Medium | Array, Hash Table, Matrix | [Python](medium/36_valid_sudoku.py) | [HTML](medium/36_valid_sudoku.html) | [Notes](medium/36_valid_sudoku.md) |
| 38 | Count and Say | Medium | String | [Python](medium/38_count_and_say.py) | [HTML](medium/38_count_and_say.html) | [Notes](medium/38_count_and_say.md) |
| 39 | Combination Sum | Medium | Array, Backtracking | [Python](medium/39_combination_sum.py) | [HTML](medium/39_combination_sum.html) | [Notes](medium/39_combination_sum.md) |
| 40 | Combination Sum II | Medium | Array, Backtracking | [Python](medium/40_combination_sum_2.py) | [HTML](medium/40_combination_sum_2.html) | [Notes](medium/40_combination_sum_2.md) |
| 42 | Trapping Rain Water | Hard | Array, Two Pointers, Dynamic Programming, Stack, Monotonic Stack | [Python](hard/42_trapping_rain_water.py) | [HTML](hard/42_trapping_rain_water.html) | [Notes](hard/42_trapping_rain_water.md) |
| 43 | Multiply Strings | Medium | Math, String, Simulation | [Python](medium/43_multiply_strings.py) | [HTML](medium/43_multiply_strings.html) | [Notes](medium/43_multiply_strings.md) |
| 45 | Jump Game II | Medium | Array, Dynamic Programming, Greedy | — | — | [Notes](medium/45_jump_game_2.md) |
| 46 | Permutations | Medium | Array, Backtracking | [Python](medium/46_permutations.py) | [HTML](medium/46_permutations.html) | [Notes](medium/46_permutations.md) |
| 76 | Minimum Window Substring | Hard | Hash Table, String, Sliding Window | [Python](hard/76_minimum_window_substring.py) | [HTML](hard/76_minimum_window_substring.html) | [Notes](hard/76_minimum_window_substring.md) |
| 84 | Largest Rectangle in Histogram | Hard | Array, Stack, Monotonic Stack | [Python](hard/84_largest_rectangle_in_histogram.py) | [HTML](hard/84_largest_rectangle_in_histogram.html) | [Notes](hard/84_largest_rectangle_in_histogram.md) |
| 128 | Longest Consecutive Sequence | Medium | Array, Hash Table, Union Find | [Python](medium/128_longest_consecutive_sequence.py) | [HTML](medium/128_longest_consecutive_sequence.html) | [Notes](medium/128_longest_consecutive_sequence.md) |
| 142 | Linked List Cycle II | Medium | Hash Table, Linked List, Two Pointers | [Python](medium/142_linked_list_cycle_2.py) | [HTML](medium/142_linked_list_cycle_2.html) | [Notes](medium/142_linked_list_cycle_2.md) |
| 143 | Reorder List | Medium | Linked List, Two Pointers, Stack, Recursion | [Python](medium/143_reorder_list.py) | [HTML](medium/143_reorder_list.html) | [Notes](medium/143_reorder_list.md) |
| 146 | LRU Cache | Medium | Hash Table, Linked List, Design, Doubly-Linked List | [Python](medium/146_lru_cache.py) | [HTML](medium/146_lru_cache.html) | [Notes](medium/146_lru_cache.md) |
| 149 | Max Points on a Line | Hard | Array, Hash Table, Math, Geometry | [Python](hard/149_max_points_on_a_line.py) | [HTML](hard/149_max_points_on_a_line.html) | [Notes](hard/149_max_points_on_a_line.md) |
| 155 | Min Stack | Medium | Stack, Design | [Python](medium/155_min_stack.py) | [HTML](medium/155_min_stack.html) | [Notes](medium/155_min_stack.md) |
| 207 | Course Schedule | Medium | DFS, BFS, Graph, Topological Sort | [Python](medium/207_course_schedule.py) | [HTML](medium/207_course_schedule.html) | [Notes](medium/207_course_schedule.md) |
| 224 | Basic Calculator | Hard | Math, String, Stack, Recursion | [Python](hard/224_basic_calculator.py) | [HTML](hard/224_basic_calculator.html) | [Notes](hard/224_basic_calculator.md) |
| 238 | Product of Array Except Self | Medium | Array, Prefix Sum | [Python](medium/238_product_of_array_except_self.py) | [HTML](medium/238_product_of_array_except_self.html) | [Notes](medium/238_product_of_array_except_self.md) |
| 239 | Sliding Window Maximum | Hard | Array, Queue, Sliding Window, Heap (Priority Queue), Monotonic Queue | [Python](hard/239_sliding_window_maximum.py) | [HTML](hard/239_sliding_window_maximum.html) | [Notes](hard/239_sliding_window_maximum.md) |
| 287 | Find the Duplicate Number | Medium | Array, Two Pointers, Binary Search, Bit Manipulation | [Python](medium/287_find_the_duplicate_number.py) | [HTML](medium/287_find_the_duplicate_number.html) | [Notes](medium/287_find_the_duplicate_number.md) |
| 381 | Insert Delete GetRandom O(1) - Duplicates allowed | Hard | Array, Hash Table, Math, Design, Randomized | [Python](hard/381_insert_delete_getrandom_o1.py) | [HTML](hard/381_insert_delete_getrandom_o1.html) | [Notes](hard/381_insert_delete_getrandom_o1.md) |
| 496 | Next Greater Element I | Easy | Array, Hash Table, Stack, Monotonic Stack | [Python](easy/496_next_greater_element_1.py) | [HTML](easy/496_next_greater_element_1.html) | [Notes](easy/496_next_greater_element_1.md) |
| 503 | Next Greater Element II | Medium | Array, Stack, Monotonic Stack | [Python](medium/503_next_greater_element_2.py) | [HTML](medium/503_next_greater_element_2.html) | [Notes](medium/503_next_greater_element_2.md) |
| 525 | Contiguous Array | Medium | Array, Hash Table, Prefix Sum | [Python](medium/525_contiguous_array.py) | [HTML](medium/525_contiguous_array.html) | [Notes](medium/525_contiguous_array.md) |
| 542 | 01 Matrix | Medium | Array, Dynamic Programming, Breadth-First Search, Matrix | [Python](medium/542_01_matrix.py) | [HTML](medium/542_01_matrix.html) | [Notes](medium/542_01_matrix.md) |
| 560 | Subarray Sum Equals K | Medium | Array, Hash Table, Prefix Sum | [Python](medium/560_subarray_sum_equals_k.py) | [HTML](medium/560_subarray_sum_equals_k.html) | [Notes](medium/560_subarray_sum_equals_k.md) |
| 630 | Course Schedule III | Hard | Array, Greedy, Heap (Priority Queue), Sorting | — | — | [Notes](hard/630_course_schedule_3.md) |
| 706 | Design HashMap | Easy | Array, Hash Table, Linked List, Design, Hash Function | [Python](easy/706_design_hashmap.py) | [HTML](easy/706_design_hashmap.html) | [Notes](easy/706_design_hashmap.md) |
| 739 | Daily Temperatures | Medium | Array, Stack, Monotonic Stack | [Python](medium/739_daily_temperatures.py) | [HTML](medium/739_daily_temperatures.html) | [Notes](medium/739_daily_temperatures.md) |
| 862 | Shortest Subarray with Sum at Least K | Hard | Array, Binary Search, Queue, Sliding Window, Heap (Priority Queue), Prefix Sum, Monotonic Queue | [Python](hard/862_shortest_subarray_with_sum_atleast_k.py) | [HTML](hard/862_shortest_subarray_with_sum_atleast_k.html) | [Notes](hard/862_shortest_subarray_with_sum_atleast_k.md) |
| 895 | Maximum Frequency Stack | Hard | Hash Table, Stack, Design, Ordered Set | [Python](hard/895_maximum_frequency_stack.py) | [HTML](hard/895_maximum_frequency_stack.html) | [Notes](hard/895_maximum_frequency_stack.md) |
| 974 | Subarray Sums Divisible by K | Medium | Array, Hash Table, Prefix Sum | [Python](medium/974_subarray_sums_divisble_by_k.py) | [HTML](medium/974_subarray_sums_divisble_by_k.html) | [Notes](medium/974_subarray_sums_divisble_by_k.md) |
| 994 | Rotting Oranges | Medium | Array, Breadth-First Search, Matrix | [Python](medium/994_rotting_oranges.py) | [HTML](medium/994_rotting_oranges.html) | [Notes](medium/994_rotting_oranges.md) |
| 1074 | Number of Submatrices That Sum to Target | Hard | Array, Hash Table, Matrix, Prefix Sum | [Python](hard/1074_number_of_submatrices_that_sum_to_target.py) | [HTML](hard/1074_number_of_submatrices_that_sum_to_target.html) | [Notes](hard/1074_number_of_submatrices_that_sum_to_target.md) |
