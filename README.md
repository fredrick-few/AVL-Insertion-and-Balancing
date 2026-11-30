# AVL Tree Insertion and Balancing

A Python implementation of a self-balancing **AVL (Adelson-Velsky and Landis) Tree** for **CCS 2214: Data Structures & Algorithms**. This program builds an AVL tree from an initial dataset, inserts a new element, detects balance factor violations, and automatically restores height balance using tree rotations.

---

## Problem Statement

1. Generate an initial AVL tree using the elements:
   ```text
   40, 30, 50, 20, 60, 35, 45, 46, 41, 70
   ```
2. Insert the element **`44`** into the existing AVL tree.
3. Detect any resulting imbalance (`|Balance Factor| > 1`) and apply the appropriate rotation to rebalance the tree.

---

## Algorithm Flowchart

```mermaid
flowchart TD
    A([Start: insert root, key]) --> B{Is root None?}
    B -- Yes --> C[Return new Node key]
    B -- No --> D{key < root.key?}
    
    D -- Yes --> E[root.left = insert root.left, key]
    D -- No --> F{key > root.key?}
    
    F -- Yes --> G[root.right = insert root.right, key]
    F -- No --> H[Return root - Duplicate]
    
    E --> I[Update root.height = 1 + max left, right]
    G --> I
    
    I --> J[Calculate balance = height left - height right]
    J --> K{Check Balance Factor}
    
    K -- "balance > 1 (Left-Heavy)" --> L{key < root.left.key?}
    L -- "Yes (LL Case)" --> M[Right Rotate root]
    L -- "No (LR Case)" --> N[Left Rotate root.left<br/>then Right Rotate root]
    
    K -- "balance < -1 (Right-Heavy)" --> O{key > root.right.key?}
    O -- "Yes (RR Case)" --> P[Left Rotate root]
    O -- "No (RL Case)" --> Q[Right Rotate root.right<br/>then Left Rotate root]
    
    K -- "-1 <= balance <= 1" --> R[Already Balanced]
    
    M --> S([Return updated root])
    N --> S
    P --> S
    Q --> S
    R --> S
```

---

## How Rebalancing Works

For every node, the **Balance Factor (BF)** is defined as:

$$\text{BF} = \text{Height}(\text{Left Subtree}) - \text{Height}(\text{Right Subtree})$$

A node remains balanced if $\text{BF} \in \{-1, 0, 1\}$. When an insertion pushes a node's balance factor outside this range, one of four rotations is triggered:

| Case | Condition | Rotation Applied |
| :--- | :--- | :--- |
| **Left-Left (LL)** | $\text{BF} > 1$ and $\text{key} < \text{root.left.key}$ | Single **Right Rotation** |
| **Right-Right (RR)** | $\text{BF} < -1$ and $\text{key} > \text{root.right.key}$ | Single **Left Rotation** |
| **Left-Right (LR)** | $\text{BF} > 1$ and $\text{key} > \text{root.left.key}$ | **Left Rotation** on left child, then **Right Rotation** on node |
| **Right-Left (RL)** | $\text{BF} < -1$ and $\text{key} < \text{root.right.key}$ | **Right Rotation** on right child, then **Left Rotation** on node |

### Trace for Inserting `44`
* Before inserting `44`, node `45` has left child `41` and no right child.
* Inserting `44` places it as the right child of `41`, giving node `45` a balance factor of **`+2`** (Left-Right imbalance).
* A **Left-Right (LR) rotation** is performed at node `45`, promoting `44` as the parent of `41` (left) and `45` (right).

---

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/fredrick-few/AVL-Insertion-and-Balancing.git
   cd AVL-Insertion-and-Balancing
   ```
2. Run the Python script:
   ```bash
   python avl_insertion.py
   ```

---

## Expected Output

```text
AVL TREE AFTER INSERTION AND BALANCING
======================================
Root: 40 (BF=-1)
    L--- 30 (BF=0)
        L--- 20 (BF=0)
        R--- 35 (BF=0)
    R--- 46 (BF=0)
        L--- 44 (BF=0)
            L--- 41 (BF=0)
            R--- 45 (BF=0)
        R--- 60 (BF=0)
            L--- 50 (BF=0)
            R--- 70 (BF=0)

Inorder Traversal:
20 30 35 40 41 44 45 46 50 60 70 

Tree Balanced: True
```