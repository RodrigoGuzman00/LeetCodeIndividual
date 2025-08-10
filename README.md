# LeetCodeIndividual - Permutations
This reposiroty contains my solution in Python to LeetCode Problem 46: Permutations.

Link to the problem: https://leetcode.com/problems/permutations/description/

The goal of the problem is to return all possible permutations of a given array of distinct integers.

## Approach
The solution uses DFS (Depth-First Search) with backtracking to explore all possible orderings of the input array.

At each recursive step, the solution:
1. Selects an unused element.
2. Adds it to the current path.
3. Continues exploring until a complete permutation is formed
4. Backtracks to try other possibilities.

   
