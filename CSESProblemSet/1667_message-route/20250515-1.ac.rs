use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashMap, VecDeque};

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

    let mut connections: HashMap<usize, Vec<usize>> = HashMap::new();
    for i in 1..=n {
        connections.insert(i, vec![]);
    }

    while std::io::stdin().read_line(&mut buf)? != 0 {
        let (a, b) = buf
            .trim_end()
            .split_once(' ')
            .map(|(a, b)| (a.parse::<usize>().unwrap(), b.parse::<usize>().unwrap()))
            .unwrap();
        connections.get_mut(&a).unwrap().push(b);
        connections.get_mut(&b).unwrap().push(a);
        buf.clear();
    }

    if let Some(path) = solve(n, connections) {
        println!("{}", path.len());
        println!(
            "{}",
            path.iter()
                .map(|i| i.to_string())
                .collect::<Vec<String>>()
                .join(" ")
        );
    } else {
        println!("IMPOSSIBLE");
    }

    Ok(())
}

fn solve(n: usize, connections: HashMap<usize, Vec<usize>>) -> Option<Vec<usize>> {
    let mut queue = BinaryHeap::new();
    queue.push(Reverse((0, 1)));

    let mut ds = vec![-1; n + 1];
    let mut path = vec![-1; n + 1];
    ds[1] = 0;

    while let Some(Reverse((_, u))) = queue.pop() {
        for &v in connections[&u].iter() {
            if ds[v] >= 0 && ds[u] + 1 >= ds[v] {
                continue;
            }

            ds[v] = ds[u] + 1;
            path[v] = u as i32;
            queue.push(Reverse((ds[v], v)));
        }
    }

    if ds[n] >= 0 {
        Some(construct_path(n, path))
    } else {
        None
    }
}

fn construct_path(n: usize, path: Vec<i32>) -> Vec<usize> {
    let mut i = n;
    let mut result = vec![i];
    while i != 1 {
        result.push(path[i] as usize);
        i = path[i] as usize;
    }

    result.reverse();
    result
}

// 5 5
// 1 2
// 1 3
// 1 4
// 2 3
// 5 4
//
// 3
// 1 4 5
