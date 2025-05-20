use std::collections::{HashMap, VecDeque};

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();

    // Read size.
    std::io::stdin().read_line(&mut buf)?;
    buf.clear();

    let mut labyrinth: Vec<Vec<char>> = vec![];

    while std::io::stdin().read_line(&mut buf)? != 0 {
        labyrinth.push(buf.trim().chars().collect());
        buf.clear();
    }

    if let Some(path) = solve(labyrinth) {
        println!("YES");
        println!("{}", path.len());
        println!("{path}");
    } else {
        println!("NO");
    }

    Ok(())
}

fn solve(labyrinth: Vec<Vec<char>>) -> Option<String> {
    let exits = find_exits(&labyrinth);

    let player_routes = find_escape_routes('A', &labyrinth, &exits, false);
    let monster_routes = find_escape_routes('M', &labyrinth, &exits, true);

    for exit in &exits {
        if !player_routes.contains_key(exit) {
            continue;
        }

        let (player_distance, player_path) = player_routes.get(exit).unwrap();

        if !monster_routes.contains_key(exit) {
            return Some(player_path.as_deref().unwrap().to_string());
        }

        let (monster_distance, _) = monster_routes.get(exit).unwrap();
        if player_distance < monster_distance {
            return Some(player_path.as_deref().unwrap().to_string());
        }
    }

    None
}

fn find_escape_routes(
    src_char: char,
    labyrinth: &Vec<Vec<char>>,
    exits: &Vec<(usize, usize)>,
    distance_only: bool,
) -> HashMap<(usize, usize), (usize, Option<String>)> {
    let mut routes = HashMap::new();

    let mut distances: Vec<Vec<Option<usize>>> =
        vec![vec![None; labyrinth[0].len()]; labyrinth.len()];
    let mut directions: Vec<Vec<Option<(i32, i32)>>> =
        vec![vec![None; labyrinth[0].len()]; labyrinth.len()];

    let mut queue = VecDeque::new();
    for i in 0..labyrinth.len() {
        for j in 0..labyrinth[0].len() {
            if labyrinth[i][j] != src_char {
                continue;
            }

            queue.push_back((i, j));
            distances[i][j] = Some(0);
        }
    }

    let offsets = vec![(1, 0), (0, 1), (-1, 0), (0, -1)];

    while let Some(u) = queue.pop_front() {
        let distance_u = distances[u.0][u.1].unwrap();
        for &offset in &offsets {
            let v = (u.0 as i32 + offset.0, u.1 as i32 + offset.1);
            if v.0 < 0
                || v.1 < 0
                || v.0 >= labyrinth.len() as i32
                || v.1 >= labyrinth[0].len() as i32
            {
                continue;
            }
            let v = (v.0 as usize, v.1 as usize);
            if labyrinth[v.0][v.1] == '#' {
                continue;
            }
            if distances[v.0][v.1].is_some() && distances[v.0][v.1].unwrap() <= distance_u + 1 {
                continue;
            }
            distances[v.0][v.1] = Some(distance_u + 1);
            directions[v.0][v.1] = Some(offset);
            queue.push_back(v);
        }
    }

    for e in exits {
        if let Some(d) = distances[e.0][e.1] {
            let path = if distance_only {
                None
            } else {
                Some(construct_path(*e, &distances, &directions))
            };
            routes.insert(*e, (d, path));
        }
    }

    routes
}

fn construct_path(
    end: (usize, usize),
    distances: &Vec<Vec<Option<usize>>>,
    directions: &Vec<Vec<Option<(i32, i32)>>>,
) -> String {
    let mut s = String::new();

    let mut u = end;
    while distances[u.0][u.1].unwrap() != 0 {
        let offset = directions[u.0][u.1].unwrap();
        match offset {
            (1, 0) => s.push('D'),
            (0, 1) => s.push('R'),
            (-1, 0) => s.push('U'),
            (0, -1) => s.push('L'),
            _ => unreachable!(),
        }
        u = (
            (u.0 as i32 - offset.0) as usize,
            (u.1 as i32 - offset.1) as usize,
        );
    }

    s.chars().rev().collect::<String>()
}

fn find_exits(labyrinth: &Vec<Vec<char>>) -> Vec<(usize, usize)> {
    let mut exits: Vec<(usize, usize)> = vec![];

    for j in 0..labyrinth[0].len() {
        if labyrinth[0][j] == '.' || labyrinth[0][j] == 'A' {
            exits.push((0, j))
        }
        if labyrinth[labyrinth.len() - 1][j] == '.' || labyrinth[labyrinth.len() - 1][j] == 'A' {
            exits.push((labyrinth.len() - 1, j))
        }
    }

    for i in 0..labyrinth.len() {
        if labyrinth[i][0] == '.' || labyrinth[i][0] == 'A' {
            exits.push((i, 0))
        }
        if labyrinth[i][labyrinth[0].len() - 1] == '.'
            || labyrinth[i][labyrinth[0].len() - 1] == 'A'
        {
            exits.push((i, labyrinth[0].len() - 1))
        }
    }

    exits
}

// 5 8
// ########
// #M..A..#
// #.#.M#.#
// #M#..#..
// #.######
