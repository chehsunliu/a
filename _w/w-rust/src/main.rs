use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashMap};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    // Read size.
    std::io::stdin().read_line(&mut buf)?;
    let (n, m) = buf
        .trim()
        .split_once(' ')
        .map(|(a, b)| (a.parse::<usize>().unwrap(), b.parse::<usize>().unwrap()))
        .unwrap();
    buf.clear();

    let mut edges: HashMap<usize, Vec<(usize, usize)>> = HashMap::new();

    while std::io::stdin().read_line(&mut buf)? != 0 {
        let values = buf
            .trim()
            .split_ascii_whitespace()
            .map(|s| s.parse::<usize>().unwrap())
            .collect::<Vec<usize>>();
        edges
            .entry(values[0] - 1)
            .or_insert(vec![])
            .push((values[1] - 1, values[2]));
        buf.clear();
    }

    println!(
        "{}",
        solve(n, edges)
            .iter()
            .map(|d| d.to_string())
            .collect::<Vec<String>>()
            .join(" ")
    );

    Ok(())
}

fn solve(n: usize, edges: HashMap<usize, Vec<(usize, usize)>>) -> Vec<usize> {
    let mut queue = BinaryHeap::new();
    let mut ds = vec![usize::MAX; n];

    queue.push(Reverse((0, 0)));
    ds[0] = 0;

    while let Some(Reverse((d_old, u))) = queue.pop() {
        let d = ds[u];
        if d < d_old {
            continue;
        }
        if let Some(vs) = edges.get(&u) {
            for &(v, weight) in vs {
                if ds[v] <= d + weight {
                    continue;
                }

                ds[v] = d + weight;
                queue.push(Reverse((ds[v], v)));
            }
        }
    }

    ds
}
