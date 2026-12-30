---
name: leetcode-workflow
description: >-
  Manages the end-to-end workflow for solving, refactoring, and documenting LeetCode problems in this repository.
  Use when the user introduces a new LeetCode problem, provides a raw question markdown file to refactor,
  shares a thought process or algorithm for review, or asks to review, test, and polish a Python solution
  according to repository guidelines and README indexes.
---

# LeetCode Workflow Guide

This skill defines the standard procedure for onboarding, refactoring, evaluating, testing, and documenting LeetCode problems in this repository.

Always follow these five sequential phases whenever a user provides a new question, a solution thought process, or a code implementation.

---

## Phase 1: Refactor Question Markdown File

When given a raw or newly created problem markdown file (`<difficulty>/<number>_<snake_case_title>.md`):

1. **Verify File Location & Naming:**
   - Place in the correct folder: `easy/`, `medium/`, or `hard/`.
   - File name pattern: `<number>_<snake_case_title>.md` (e.g., `medium/525_contiguous_array.md`).

2. **Format to Repository Standards:**
   - **Header:** `# <Number>. <Title>`
   - **Metadata:**
     ```markdown
     **Difficulty:** Easy | Medium | Hard  
     **Topics:** Topic1, Topic2, Topic3  

     ---
     ```
     *(Note the two trailing spaces after each metadata line for markdown line breaks)*
   - **Problem Statement:**
     ```markdown
     ## Problem Statement

     <Cleanly formatted statement with backticks for variable names, values, and math expressions>

     ---
     ```
   - **Examples Section:**
     ```markdown
     ## Examples

     ### Example 1

     **Input:**
     ```text
     nums = [0, 1]
     ```

     **Output:**
     ```text
     2
     ```

     **Explanation:**  
     <Explanation text>
     ```
   - **Constraints Section:**
     - Always fix copy-paste exponent issues (e.g., turn `105` into `10^5` or `$10^5$`).
     ```markdown
     ---

     ## Constraints

     - `1 <= nums.length <= 10^5`
     - `nums[i]` is either `0` or `1`.
     ```

---

## Phase 2: Review and Judge Algorithmic Thought Process

When the user shares their solution approach, intuition, or plan:

1. **Algorithmic Validation:**
   - Determine if the proposed approach is mathematically and logically sound.
   - Check if the time and space complexity will pass within the problem's constraints (typically $O(n)$ or $O(n \log n)$ for $n \le 10^5$, $O(n^2)$ only if $n \le 10^3$).

2. **Deliver an Explicit Verdict:**
   - **If fully correct:** Explicitly affirm: *"Your approach is completely correct and optimal."*
   - **If partially correct or missing pieces:** Highlight what works, point out gaps, and clarify uncertainties (e.g., whether a hash map should store indices vs. frequencies, handling initial state/base cases like `{0: -1}`).
   - **If flawed:** Gently explain why the approach breaks down with a concrete counterexample.

3. **Edge Case Analysis:**
   - Always brainstorm and list critical edge cases:
     - Minimal sizes: empty array, single element, array of length 2.
     - Homogeneous inputs: all zeros, all ones, all identical numbers.
     - Sign and range boundaries: negative values, zero, max/min integer limits.
     - Alternating patterns or worst-case distributions.
     - Unfound results / no-op cases (e.g., no valid subarray, returning 0 or -1).

---

## Phase 3: Review, Test, and Judge Python Implementation

When reviewing or writing the Python solution file (`<difficulty>/<number>_<snake_case_title>.py`):

1. **Enforce Repository Coding Guidelines (from README.md):**
   - **Casing:** STRICTLY use **`camelCase`** for variable names, helper function names, and method arguments (e.g., `prefixIndices`, `currentSum`, `maxLength`, `findMaxLength`), even in Python.
   - **Indentation:** Exactly **4 spaces**. Never use tabs.
   - **Type Annotations:** Use Python 3 type hints (`nums: list[int] -> int`, `bool`, etc.).
   - **Complexity Comments:** Include comments specifying Time Complexity and Space Complexity right above or inside the method:
     ```python
     # Time Complexity: O(n) where n = len(nums); single pass with O(1) hash map operations.
     # Space Complexity: O(n) in the worst case to store prefix sums in prefixIndices.
     ```

2. **Automated Sandbox Testing:**
   - Execute a test script using `run_command` in the terminal sandbox to run test cases:
     - Include all problem example cases.
     - Include custom test cases covering the edge cases identified in Phase 2.
   - Verify that test cases pass with 0 errors.

3. **Review & Evaluation:**
   - Present test run results.
   - Give feedback on code clarity, cleanliness, and adherence to the repo's guidelines.
   - Suggest optimizations if any redundant operations or allocations can be avoided.

---

## Phase 4: Create Interactive HTML Visualization

Automatically create (or update) a matching `<difficulty>/<number>_<snake_case_title>.html` visualization whenever a Python solution is completed:

1. **Exact Algorithm & Variable Fidelity:**
   - Visualize the **exact algorithm, data structures, and `camelCase` variable names** implemented in `<difficulty>/<number>_<snake_case_title>.py`.
2. **Self-Contained Format:**
   - Single `.html` file with inline CSS and JS and **zero external CDN or network dependencies** so it works offline via `file://`.
3. **Required UI & Controls:**
   - Header showing problem number, title, difficulty badge, and Time/Space complexity from the `.py` comments.
   - Preset input selector (2–3 presets including Example 1 and an edge case).
   - Step-by-step playback controls (`Reset`, `Prev`, `Play/Pause`, `Next`, speed slider, step counter).
   - Visual stage tailored to the algorithm, live variable/state inspector, plain-English step explanation, and compact Python snippet highlighting the active step.
4. **Validation:**
   - Verify the inline `<script>` passes `node --check` and simulates all presets cleanly with zero runtime errors.

---

## Phase 5: Maintain Repository Index

Ensure the workspace stays clean and synchronized:

1. **Update `README.md`:**
   - **Directory Tree:** Add newly created `.md`, `.py`, and `.html` files under the corresponding category (`easy/`, `medium/`, or `hard/`) in numerical order.
   - **Problem Index Table:** Add a row sorted by problem number:
     ```markdown
     | <number> | <Title> | <Difficulty> | <Topics> | [Python](<difficulty>/<number>_<snake_case_title>.py) | [Visualization](<difficulty>/<number>_<snake_case_title>.html) | [Notes](<difficulty>/<number>_<snake_case_title>.md) |
     ```
2. **Clickable File Links:**
   - Always reference modified or created files using clickable markdown links with `file://` scheme in direct chat responses.
