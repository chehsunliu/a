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

    let mut friendships: HashMap<usize, Vec<usize>> = HashMap::new();
    for i in 0..n {
        friendships.insert(i, vec![]);
    }

    while std::io::stdin().read_line(&mut buf)? != 0 {
        let (a, b) = buf
            .trim_end()
            .split_once(' ')
            .map(|(a, b)| {
                (
                    a.parse::<usize>().unwrap() - 1,
                    b.parse::<usize>().unwrap() - 1,
                )
            })
            .unwrap();
        friendships.get_mut(&a).unwrap().push(b);
        friendships.get_mut(&b).unwrap().push(a);
        buf.clear();
    }

    if let Some(path) = solve(n, friendships) {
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

fn solve(n: usize, friendships: HashMap<usize, Vec<usize>>) -> Option<Vec<usize>> {
    let mut teams: Vec<Option<i32>> = vec![None; n];

    for u in 0..n {
        if teams[u].is_some() {
            continue;
        }

        let mut queue = VecDeque::new();
        queue.push_back((0, u));
        teams[u] = Some(0);

        while let Some((team_u, u)) = queue.pop_front() {
            for &v in &friendships[&u] {
                let team_v = 1 - team_u;
                if let Some(old_team_v) = teams[v] {
                    if team_v != old_team_v {
                        return None;
                    }
                    continue;
                }

                teams[v] = Some(team_v);
                queue.push_back((team_v, v));
            }
        }
    }

    Some(teams.iter().map(|x| x.unwrap() as usize + 1).collect())
}

// 5 3
// 1 2
// 1 3
// 4 5
//
// 1 2 2 1 2
//
//   1   4
//  / \   \
// 2   3   5
