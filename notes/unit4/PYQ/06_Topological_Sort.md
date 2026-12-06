# Topological Sort — 2024 Q3, 10 marks

Kahn’s algorithm: indegree counts remaining prerequisites. A vertex with indegree zero can be processed. Removing its outgoing edges decreases indegree of dependent vertices. Queue stores available vertices. A complete ordering exists only for a DAG.

## Pseudocode

```text
TopologicalSort(G):

    // Count incoming edges for each vertex
    initialize indegree[V] to 0
    for each edge (u, v) in G:
        indegree[v] = indegree[v] + 1

    // Find vertices with no prerequisites
    Q = empty queue
    for each vertex v:
        if indegree[v] == 0:
            enqueue(Q, v)

    result = empty list
    while Q is not empty:

        // Complete a course with no prerequisites
        u = dequeue(Q)
        append u to result

        // Remove its effect on dependent courses
        for each neighbour v of u:
            indegree[v] = indegree[v] - 1

            // Are all prerequisites completed?
            if indegree[v] == 0:
                enqueue(Q, v)

    // Did we process every vertex?
    if length(result) != V:
        print "Cycle exists"
        return

    return result
```

## Dry run and complexity

PYQ prerequisites: LA15 none; LA16 LA15; LA22 none; LA31 LA15; LA32 LA16,LA31; LA126 LA22,LA32; LA127 LA16; LA141 LA22,LA16; LA169 LA32. Initial Q=[LA15,LA22]. Processing LA15 releases LA16 and LA31; LA22 reduces LA126 and LA141; LA16 releases LA127 and LA141; LA31 releases LA32; LA32 releases LA126 and LA169. One valid FIFO order: LA15, LA22, LA16, LA31, LA127, LA141, LA32, LA126, LA169. Time O(V+E), space O(V) excluding graph.
