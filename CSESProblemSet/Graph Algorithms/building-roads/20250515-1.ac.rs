use std::collections::{HashMap, VecDeque};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    // Read size.
    std::io::stdin().read_line(&mut buf)?;
    let (n, _) = buf
        .trim_end()
        .split_once(' ')
        .map(|(a, b)| (a.parse::<usize>().unwrap(), b.parse::<usize>().unwrap()))
        .unwrap();
    buf.clear();

    let mut edges: HashMap<usize, Vec<usize>> = HashMap::new();
    for i in 1..=n {
        edges.insert(i, vec![]);
    }

    while std::io::stdin().read_line(&mut buf)? != 0 {
        let (a, b) = buf
            .trim_end()
            .split_once(' ')
            .map(|(a, b)| (a.parse::<usize>().unwrap(), b.parse::<usize>().unwrap()))
            .unwrap();
        edges.get_mut(&a).unwrap().push(b);
        edges.get_mut(&b).unwrap().push(a);
        buf.clear();
    }

    let new_edges = solve(n, edges);
    println!("{}", new_edges.len());
    for edge in new_edges {
        println!("{} {}", edge.0, edge.1);
    }

    Ok(())
}

fn solve(n: usize, edges: HashMap<usize, Vec<usize>>) -> Vec<(usize, usize)> {
    let mut visited = vec![false; n + 1];
    let mut groups: HashMap<usize, Vec<usize>> = HashMap::new();
    let mut group_count = 0;

    for v in 1..=n {
        if visited[v] {
            continue;
        }

        let mut queue = VecDeque::new();
        queue.push_back(v);

        while let Some(v) = queue.pop_front() {
            if visited[v] {
                continue;
            }

            visited[v] = true;
            if let Some(nodes) = groups.get_mut(&group_count) {
                nodes.push(v);
            } else {
                groups.insert(group_count, vec![v]);
            }

            for &u in edges.get(&v).unwrap() {
                queue.push_back(u);
            }
        }

        group_count += 1
    }

    let mut ans: Vec<(usize, usize)> = vec![];
    for i in 1..group_count {
        ans.push((groups.get(&(i - 1)).unwrap()[0], groups.get(&i).unwrap()[0]));
    }

    ans
}

// 4 2
// 1 2
// 3 4
//
// 1-2
// 3-4
//
// 1
// 2 3

// 10 10
// 3 9
// 6 8
// 9 10
// 7 8
// 8 10
// 7 10
// 1 9
// 8 9
// 6 9
// 2 7
//
// 2
// 1 4
// 4 5