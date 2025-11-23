'''
/*
 * Activity 1 & 2, 3.1.4
 */
public class StandardArrayAlgorithms
{
  public static void main(String[] args)
  {
    // Instruction 1: Recreated the StandardArrayAlgorithms program in VS Code
    int[] goals = {1, 2, 0, 3, 2, 4, 2, 1, 0, 2, 0, 1, 3, 2};
    
    int sum = 0;
    for (int i = 0; i < goals.length; i++)
      sum += goals[i];

    System.out.println("All goals: " + sum);

    // Instruction 2: Calculate average as a double instead of int
    double average = (double) sum / goals.length;

    System.out.println("Average goals: " + average);
  }
}
'''

'''
/*
 * Activity 3,4,5 3.1.4
 */
public class StandardArrayAlgorithms
{
  public static void main(String[] args)
  {
    // Instruction 1: Recreated the StandardArrayAlgorithms program in VS Code
    int[] goals = {1, 2, 0, 3, 2, 4, 2, 1, 0, 2, 0, 1, 3, 2};
    
    int sum = 0;
    for (int i = 0; i < goals.length; i++)
      sum += goals[i];

    System.out.println("All goals: " + sum);

    // Instruction 2: Calculate average as a double
    double average = (double) sum / goals.length;
    System.out.println("Average goals: " + average);

    // Instruction 3: Create a max variable set to the first element
    int max = goals[0];

    // Instruction 5 (prep): Create a min variable set to the first element
    int min = goals[0];

    // Instruction 4 & 5: Loop from second element and find max and min
    for (int i = 1; i < goals.length; i++)
    {
      // Instruction 4: Update max when a larger value is found
      if (goals[i] > max)
        max = goals[i];

      // Instruction 5: Update min when a smaller value is found
      if (goals[i] < min)
        min = goals[i];
    }

    System.out.println("Max goals: " + max);
    System.out.println("Min goals: " + min);
  }
}
'''

'''
/*
 * Activity 3.1.4
 */
public class StandardArrayAlgorithms
{
  public static void main(String[] args)
  {
    // Instruction 1: Recreated the StandardArrayAlgorithms program in VS Code
    int[] goals = {1, 2, 0, 3, 2, 4, 2, 1, 0, 2, 0, 1, 3, 2};
    
    int sum = 0;
    for (int i = 0; i < goals.length; i++)
      sum += goals[i];

    System.out.println("All goals: " + sum);

    // Instruction 2: Calculate average as a double
    double average = (double) sum / goals.length;
    System.out.println("Average goals: " + average);

    // Instruction 3: Create a max variable set to the first element
    int max = goals[0];
    // Instruction 5 (prep): Create a min variable set to the first element
    int min = goals[0];

    // Instruction 4 & 5: Loop from second element and find max and min
    for (int i = 1; i < goals.length; i++)
    {
      // Instruction 4: Update max when a larger value is found
      if (goals[i] > max)
        max = goals[i];

      // Instruction 5: Update min when a smaller value is found
      if (goals[i] < min)
        min = goals[i];
    }

    System.out.println("Max goals: " + max);
    System.out.println("Min goals: " + min);

    // Instruction 7: Create an array of Player objects
    Player[] players = {
      new Player("Alex", 12), new Player("Aiden", 13),
      new Player("Bobbie", 18), new Player("Blaine", 20),
      new Player("Chris", 15), new Player("Charlie", 15)
    };

    // Instruction 8: Use a while loop to see if any player is 18 or older
    boolean hasValue = false;
    int index = 0;

    while (index < players.length && !hasValue)
    {
      if (players[index].getAge() >= 18)
        hasValue = true;
      index++;
    }

    // Instruction 9: Report if such a player was found
    if (hasValue)
      System.out.println("There is at least one player who is 18 or older.");
    else
      System.out.println("No players are 18 or older.");

    // Instruction 10: Test by changing player ages in the array
    // (Manually modify Player ages above to verify algorithm.)
  }
}

'''

'''
/*
 * Activity 3.1.4
 */
public class StandardArrayAlgorithms
{
  public static void main(String[] args)
  {
    // Instruction 1: Recreated the StandardArrayAlgorithms program in VS Code
    int[] goals = {1, 2, 0, 3, 2, 4, 2, 1, 0, 2, 0, 1, 3, 2};
    
    int sum = 0;
    for (int i = 0; i < goals.length; i++)
      sum += goals[i];

    System.out.println("All goals: " + sum);

    // Instruction 2: Calculate average as a double
    double average = (double) sum / goals.length;
    System.out.println("Average goals: " + average);

    // Instruction 3: Create a max variable set to the first element
    int max = goals[0];
    // Instruction 5 (prep): Create a min variable set to the first element
    int min = goals[0];

    // Instruction 4 & 5: Loop from second element and find max and min
    for (int i = 1; i < goals.length; i++)
    {
      if (goals[i] > max)
        max = goals[i];

      if (goals[i] < min)
        min = goals[i];
    }

    System.out.println("Max goals: " + max);
    System.out.println("Min goals: " + min);

    // Instruction 7: Restore original player values
    Player[] players = {
      new Player("Alex", 12), new Player("Aiden", 13),
      new Player("Bobbie", 18), new Player("Blaine", 20),
      new Player("Chris", 15), new Player("Charlie", 15)
    };

    // Instruction 8: Determine if any player is 18 or older using a while loop
    boolean hasValue = false;
    int index = 0;

    while (index < players.length && !hasValue)
    {
      if (players[index].getAge() >= 18)
        hasValue = true;
      index++;
    }

    // Instruction 9: Report if such a player was found
    if (hasValue)
      System.out.println("There is at least one player who is 18 or older.");
    else
      System.out.println("No players are 18 or older.");

    // Instruction 10: Test by modifying ages manually in the array above

    // Instruction 12: Check if ALL players are under 21 using an enhanced for loop
    boolean allHaveValue = true;
    for (Player p : players)
    {
      if (p.getAge() >= 21)
        allHaveValue = false;
    }

    // Report result for instruction 12
    if (allHaveValue)
      System.out.println("All players are under 21.");
    else
      System.out.println("Not all players are under 21.");

    // Instruction 13: Change a player's age above to test the algorithm
  }
}

'''


'''
/*
 * Activity 3.1.4
 */
public class StandardArrayAlgorithms
{
  public static void main(String[] args)
  {
    // Instruction 1: Recreated the StandardArrayAlgorithms program in VS Code
    int[] goals = {1, 2, 0, 3, 2, 4, 2, 1, 0, 2, 0, 1, 3, 2};
    
    int sum = 0;
    for (int i = 0; i < goals.length; i++)
      sum += goals[i];

    System.out.println("All goals: " + sum);

    // Instruction 2: Calculate average as a double
    double average = (double) sum / goals.length;
    System.out.println("Average goals: " + average);

    // Instruction 3: Create a max variable set to the first element
    int max = goals[0];
    // Instruction 5 (prep): Create a min variable set to the first element
    int min = goals[0];

    // Instruction 4 & 5: Loop from second element and find max and min
    for (int i = 1; i < goals.length; i++)
    {
      if (goals[i] > max)
        max = goals[i];

      if (goals[i] < min)
        min = goals[i];
    }

    System.out.println("Max goals: " + max);
    System.out.println("Min goals: " + min);

    // Instruction 14: Restore the original player values again
    Player[] players = {
      new Player("Alex", 12), new Player("Aiden", 13),
      new Player("Bobbie", 18), new Player("Blaine", 20),
      new Player("Chris", 15), new Player("Charlie", 15)
    };

    // Instruction 8: Determine if any player is 18 or older using a while loop
    boolean hasValue = false;
    int index = 0;

    while (index < players.length && !hasValue)
    {
      if (players[index].getAge() >= 18)
        hasValue = true;
      index++;
    }

    // Instruction 9: Report if such a player was found
    if (hasValue)
      System.out.println("There is at least one player who is 18 or older.");
    else
      System.out.println("No players are 18 or older.");

    // Instruction 10: Test by modifying ages above

    // Instruction 12: Check if all players are under 21
    boolean allHaveValue = true;
    for (Player p : players)
    {
      if (p.getAge() >= 21)
        allHaveValue = false;
    }

    if (allHaveValue)
      System.out.println("All players are under 21.");
    else
      System.out.println("Not all players are under 21.");

    // Instruction 13: Change ages above to test this

    // Instruction 15: Count how many players are 15 years old
    int count15 = 0;
    for (Player p : players)
    {
      if (p.getAge() == 15)
        count15++;
    }

    System.out.println("Number of players who are 15: " + count15);

    // Instruction 16: Test by changing player ages so no one is 15
  }
}

'''


'''
/*
 * Activity 3.1.4
 */
public class StandardArrayAlgorithms
{
  public static void main(String[] args)
  {
    // Instruction 1: Recreated the StandardArrayAlgorithms program in VS Code
    int[] goals = {1, 2, 0, 3, 2, 4, 2, 1, 0, 2, 0, 1, 3, 2};
    
    int sum = 0;
    for (int i = 0; i < goals.length; i++)
      sum += goals[i];

    System.out.println("All goals: " + sum);

    // Instruction 2: Calculate average as a double
    double average = (double) sum / goals.length;
    System.out.println("Average goals: " + average);

    // Instruction 3: Create a max variable set to the first element
    int max = goals[0];
    // Instruction 5 (prep): Create a min variable set to the first element
    int min = goals[0];

    // Instruction 4 & 5: Loop from second element and find max and min
    for (int i = 1; i < goals.length; i++)
    {
      if (goals[i] > max)
        max = goals[i];

      if (goals[i] < min)
        min = goals[i];
    }

    System.out.println("Max goals: " + max);
    System.out.println("Min goals: " + min);

    // Instruction 14: Restore the original player values again
    Player[] players = {
      new Player("Alex", 12), new Player("Aiden", 13),
      new Player("Bobbie", 18), new Player("Blaine", 20),
      new Player("Chris", 15), new Player("Charlie", 15)
    };

    // Instruction 8: Determine if any player is 18 or older using a while loop
    boolean hasValue = false;
    int index = 0;

    while (index < players.length && !hasValue)
    {
      if (players[index].getAge() >= 18)
        hasValue = true;
      index++;
    }

    // Instruction 9: Report if such a player was found
    if (hasValue)
      System.out.println("There is at least one player who is 18 or older.");
    else
      System.out.println("No players are 18 or older.");

    // Instruction 10: Test by modifying ages manually in the array above

    // Instruction 12: Check if all players are under 21
    boolean allHaveValue = true;
    for (Player p : players)
    {
      if (p.getAge() >= 21)
        allHaveValue = false;
    }

    if (allHaveValue)
      System.out.println("All players are under 21.");
    else
      System.out.println("Not all players are under 21.");

    // Instruction 13: Change ages above to test this

    // Instruction 15: Count how many players are age 15
    int count15 = 0;
    for (Player p : players)
    {
      if (p.getAge() == 15)
        count15++;
    }

    System.out.println("Number of players who are 15: " + count15);

    // Instruction 16: Test by modifying ages above

    // Instruction 18: Display consecutive pairs of players
    for (int i = 0; i < players.length; i += 2)
    {
      System.out.println(players[i].getName() + " and " + players[i + 1].getName());
    }
  }
}

'''

'''
    // Instruction 19: Implement Mystery Pseudocode 1
    int[] mystery = {1, 2, 3, 4, 5, 6};  

    for (int i = 0; i < mystery.length - 1; i++)
    {
      int temp = mystery[i];            // set a temp variable to current element
      mystery[i] = mystery[i + 1];      // replace current element with next element
      mystery[i + 1] = temp;            // move temp value into the next position
    }

    // Instruction 20: This algorithm swaps each element with the one after it (pairwise swaps).

'''

'''
    // Instruction 21: Implement Mystery Pseudocode 2
    int[] mystery2 = {1, 2, 3, 4, 5, 6};  

    for (int i = mystery2.length - 1; i > 0; i--)
    {
      int temp = mystery2[i - 1];   // store the previous element
      mystery2[i - 1] = mystery2[i]; // move current element backward
      mystery2[i] = temp;            // move temp into current position
    }

    // Instruction 22: This algorithm swaps each element with the one before it (reverse pairwise swap).

'''

'''
    // Instruction 23: Reverse an array using two-pointer swap
    int[] reverseArray = {1, 2, 3, 4, 5, 6};

    int start = 0;
    int end = reverseArray.length - 1;

    while (start < end)
    {
      int temp = reverseArray[start];      // swap start and end
      reverseArray[start] = reverseArray[end];
      reverseArray[end] = temp;

      start++;   // move start forward
      end--;     // move end backward
    }

'''

'''
/*
 * Activity 3.1.4
 */
public class RandomPermRunner
{
  public static void main(String[] args)
  {
    int[] randNums = RandomPermutation.next(10);
    for (int r : randNums)
    {
      System.out.println(r);
    }
    
    System.out.println();
    
    String[] str = {"a", "b", "c", "d", "e"};
    String[] randStr = RandomPermutation.next(str);
    for (String r : randStr)
    {
      System.out.println(r);
    }
    
  }
}

'''


'''
FRQ PART A

public boolean isDuplicate(String newName)
{
    for (Player p : players)
    {
        if (newName.equals(p.getName()))
            return true;
    }
    return false;
}



FRQ PART B

public boolean checkForDups()
{
    for (int i = 0; i < players.length; i++)
    {
        for (int j = i + 1; j < players.length; j++)
        {
            if (!players[i].getName().equals("") &&
                players[i].getName().equals(players[j].getName()))
            {
                return true;
            }
        }
    }
    return false;
}

'''

'''
// Returns true if the given name already appears in the players array
public boolean isDuplicate(String newName)
{
    for (Player p : players)
    {
        if (newName.equals(p.getName()))
            return true;
    }
    return false;
}

// Returns true if any two players share the same non-empty name
public boolean checkForDups()
{
    for (int i = 0; i < players.length; i++)
    {
        for (int j = i + 1; j < players.length; j++)
        {
            if (!players[i].getName().equals("") &&
                players[i].getName().equals(players[j].getName()))
            {
                return true;
            }
        }
    }
    return false;
}

'''