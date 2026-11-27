---
slug: Special Data structures 
title: Special Data structures
abstract: Special Data structures
---

## Functional requirements (FR)

- Support the core operation of special data structures
- Expose a clean API for external integration
- Enable CRUD operations for the main entity
- Provide validation and graceful error handling for user input

## Non-functional requirements (NFR)

- Handle at least 10 000 concurrent users
- Provide sub‑second response latency for read operations
- Ensure data is encrypted at rest and in transit
- Achieve 99.9 % availability
- Be horizontally scalable
- Log all critical operations with auditable trails

## Binary Indexed Tree or Fenwick Tree

A Fenwick tree, also called a binary indexed tree (BIT), is a data structure that provides a way to represent an array of numbers in an array allowing a way to efficiently update elements and calculate range sums on a list of numbers.

It is often used for storing frequencies and manipulating cumulative frequency tables.

Given an array 𝑎[], and two types of operations are to be performed on it.

- Change the value stored at an index i. (This is called a point update operation)
- Find the sum of a prefix of length k. (This is called a range sum query)

int a[] = {2, 1, 1, 3, 2, 3, 4, 5, 6, 7, 8};

The naive solution has time complexity of O(1) for query 1 and O(n) for query

### For construction of BITree

step by step isolate the last set bits(LSB) and add the value to those indices.

example:

```txt
say we want to update the index 13
then 
binary for 13 = 1101
first iteration: LSB = 1, so add 1 to 13 and add the value at 14 index as well
second iteration: 14(1110): LSB=2, so add 2 to 14 and add the value at 16 index as well
third iteration: 16(10000): LSB=16, so add 16 to 16 and add the value at 32 index as well

this goes on until the LSB<N (the size of given array)
```

for the index being 1 we shall add this number to indeces
<br>i= 1 -i= -1 i&-i= 1
<br>i= 10 -i= -10 i&-i= 10
<br>i= 100 -i= -100 i&-i= 100
<br>i= 1000 -i= -1000 i&-i= 1000
<br>
<br>for the index being 2 we shall add this number to indeces
<br>i= 10 -i= -10 i&-i= 10
<br>i= 100 -i= -100 i&-i= 100
<br>i= 1000 -i= -1000 i&-i= 1000
<br>
<br>for the index being 3 we shall add this number to indeces
<br>i= 11 -i= -11 i&-i= 1
<br>i= 100 -i= -100 i&-i= 100
<br>i= 1000 -i= -1000 i&-i= 1000
<br>
<br>for the index being 4 we shall add this number to indeces
<br>i= 100 -i= -100 i&-i= 100
<br>i= 1000 -i= -1000 i&-i= 1000
<br>
<br>for the index being 5 we shall add this number to indeces
<br>i= 101 -i= -101 i&-i= 1
<br>i= 110 -i= -110 i&-i= 10
<br>i= 1000 -i= -1000 i&-i= 1000
<br>
<br>for the index being 6 we shall add this number to indeces
<br>i= 110 -i= -110 i&-i= 10
<br>i= 1000 -i= -1000 i&-i= 1000
<br>
<br>for the index being 7 we shall add this number to indeces
<br>i= 111 -i= -111 i&-i= 1
<br>i= 1000 -i= -1000 i&-i= 1000
<br>
<br>for the index being 8 we shall add this number to indeces
<br>i= 1000 -i= -1000 i&-i= 1000
<br>
<br>for the index being 9 we shall add this number to indeces
<br>i= 1001 -i= -1001 i&-i= 1
<br>i= 1010 -i= -1010 i&-i= 10
<br>
<br>for the index being 10 we shall add this number to indeces
<br>i= 1010 -i= -1010 i&-i= 10
<br>
<br>for the index being 11 we shall add this number to indeces
<br>i= 1011 -i= -1011 i&-i= 1
<br>i= 100 -i= -100 i&-i= 100
<br>i= 1000 -i= -1000 i&-i= 1000

```java
   private void constructBITree(int[] arr, int n) {
       for(int i=1; i<=n; i++) {
            BITree[i] = 0; 
       }
       for(int i = 0; i < n; i++) {
           updateBIT(n, i, arr[i]);
       }
   }

   public static void updateBIT(int n, int index, int val) { 
       index = index + 1; 
       while(index <= n) 
       { 
           BITree[index] += val; 
           index += index & (-index); 
       } 
   } 
```

Finally
The BI Tree becomes: [0, 2, 3, 1, 7, 2, 5, 4, 21, 6, 13, 8]

### To Query

get the value at that position and keep toggling the LSB and add value at that position until the number becomes 0.

```java
   int getSum(int index) 
   { 
       int sum = 0;
       index = index + 1; 
       while(index>0) 
       { 
           sum += BITree[index]; 
           index -= index & (-index); 
       } 
       return sum; 
   } 
```

To test the code you can use the below sample

```java
import java.util.Arrays;

public class Bitree {
   final static int MAX = 1000;      
   static int BITree[] = new int[MAX]; 
   public static void main(String[] args) {
       int arr[] = {2, 1, 1, 3, 2, 3, 4, 5, 6, 7, 8}; 
       Bitree tree = new Bitree(); 
       tree.constructBITree(arr, arr.length); 
       arr[3] = arr[3] + 6; 
       updateBIT(arr.length, 3, 6);  
   }
}
```
## Suffix Tree

{% pdf "assets/gitbook/pdf/suffixtrees.pdf" %}
Credit: https://www.cs.cmu.edu/~ckingsf/bioinfo-lectures/suffixtrees.pdf

### Building the suffix tree

{% pdf "assets/gitbook/pdf/ukkenon.pdf" %}
Credit: https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=b30b2c4759e8bdd872af415562fe55e964a6d176

```java

class SuffixTreeNode {
    SuffixTreeNode[] children;
    SuffixTreeNode suffixLink;
    int start;
    int[] end;
    int suffixIndex;

    public SuffixTreeNode()
    {
        this.children
            = new SuffixTreeNode[256]; // Assuming ASCII
                                       // characters
        this.suffixLink = null;
        this.start = 0;
        this.end = new int[1];
        this.suffixIndex = -1;
    }
}

public class SuffixTree {
    static char[] text;
    static SuffixTreeNode root;
    static SuffixTreeNode lastNewNode;
    static SuffixTreeNode activeNode;
    static int count;
    static int activeEdge = -1;
    static int activeLength = 0;
    static int remainingSuffixCount = 0;
    static int leafEnd = -1;
    static int[] rootEnd;
    static int[] splitEnd;
    static int size = -1;

    public static SuffixTreeNode newNode(int start,
                                         int[] end)
    {
        count++;
        SuffixTreeNode node = new SuffixTreeNode();
        for (int i = 0; i < 256; i++) {
            node.children[i] = null;
        }
        node.suffixLink = root;
        node.start = start;
        node.end = end;
        node.suffixIndex = -1;
        return node;
    }

    public static int edgeLength(SuffixTreeNode n)
    {
        return n.end[0] - n.start + 1;
    }

    public static boolean walkDown(SuffixTreeNode currNode)
    {
        if (activeLength >= edgeLength(currNode)) {
            activeEdge
                = text[size - remainingSuffixCount + 1]
                  - ' ';
            activeLength -= edgeLength(currNode);
            activeNode = currNode;
            return true;
        }
        return false;
    }

    public static void extendSuffixTree(int pos)
    {
        leafEnd = pos;
        remainingSuffixCount++;
        lastNewNode = null;

        while (remainingSuffixCount > 0) {

            if (activeLength == 0) {
                activeEdge = text[pos] - ' ';
            }

            if (activeNode.children[activeEdge] == null) {
                activeNode.children[activeEdge]
                    = newNode(pos, new int[] { leafEnd });

                if (lastNewNode != null) {
                    lastNewNode.suffixLink = activeNode;
                    lastNewNode = null;
                }
            }
            else {
                SuffixTreeNode next
                    = activeNode.children[activeEdge];
                if (walkDown(next)) {
                    continue;
                }

                if (text[next.start + activeLength]
                    == text[pos]) {
                    if (lastNewNode != null
                        && activeNode != root) {
                        lastNewNode.suffixLink = activeNode;
                        lastNewNode = null;
                    }

                    activeLength++;
                    break;
                }

                splitEnd = new int[] { next.start
                                       + activeLength - 1 };
                SuffixTreeNode split
                    = newNode(next.start, splitEnd);
                activeNode.children[activeEdge] = split;

                split.children[text[pos] - ' ']
                    = newNode(pos, new int[] { leafEnd });
                next.start += activeLength;
                split.children[activeEdge] = next;

                if (lastNewNode != null) {
                    lastNewNode.suffixLink = split;
                }

                lastNewNode = split;
            }

            remainingSuffixCount--;
            if (activeNode == root && activeLength > 0) {
                activeLength--;
                activeEdge
                    = text[pos - remainingSuffixCount + 1]
                      - ' ';
            }
            else if (activeNode != root) {
                activeNode = activeNode.suffixLink;
            }
        }
    }

    public static void print(int i, int j)
    {
        for (int k = i; k <= j; k++) {
            System.out.print(text[k]);
        }
    }

    public static void setSuffixIndexByDFS(SuffixTreeNode n,
                                           int labelHeight)
    {
        if (n == null)
            return;

        if (n.start != -1) {
            print(n.start, n.end[0]);
        }
        int leaf = 1;
        for (int i = 0; i < 256; i++) {
            if (n.children[i] != null) {
                if (leaf == 1 && n.start != -1) {
                    System.out.println(" [" + n.suffixIndex
                                       + "]");
                }

                leaf = 0;
                setSuffixIndexByDFS(
                    n.children[i],
                    labelHeight
                        + edgeLength(n.children[i]));
            }
        }
        if (leaf == 1) {
            n.suffixIndex = size - labelHeight;
            System.out.println(" [" + n.suffixIndex + "]");
        }
    }

    public static void
    freeSuffixTreeByPostOrder(SuffixTreeNode n)
    {
        if (n == null)
            return;

        for (int i = 0; i < 256; i++) {
            if (n.children[i] != null) {
                freeSuffixTreeByPostOrder(n.children[i]);
            }
        }
        if (n.suffixIndex == -1) {
            n.end = null;
        }
    }

    public static void buildSuffixTree()
    {
        size = text.length;
        rootEnd = new int[1];
        rootEnd[0] = -1;

        root = newNode(-1, rootEnd);

        activeNode = root;
        for (int i = 0; i < size; i++) {
            extendSuffixTree(i);
        }
        int labelHeight = 0;
        setSuffixIndexByDFS(root, labelHeight);

        freeSuffixTreeByPostOrder(root);
    }

    public static void main(String[] args)
    {
        text = "abbc".toCharArray();
        buildSuffixTree();
        System.out.println(
            "Number of nodes in suffix tree are " + count);
    }
}

```
