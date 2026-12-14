use std::cmp::max;
use std::collections::{HashMap, HashSet, VecDeque};

#[derive(Debug)]
struct NodeInfo {
    distances: [i32; 4],
    children: HashSet<i32>,
}

impl NodeInfo {
    fn new(children: &[i32]) -> NodeInfo {
        NodeInfo {
            distances: [0, 0, 0, 0],
            children: HashSet::from_iter(children.iter().map(|x| *x)),
        }
    }

    fn add_children(&mut self, children: &[i32]) {
        children.into_iter().for_each(|x| {
            self.children.insert(*x);
        });
    }
}

// 2^32 = (2^10)^3 * 4 ~= 10^9 * 4
fn main() -> std::io::Result<()> {
    let mut buf = String::new();
    let mut nodes: HashMap<i32, NodeInfo> = HashMap::new();

    while std::io::stdin().read_line(&mut buf)? > 0 {
        let (s_left, s_right) = buf.trim().split_once('-').unwrap();
        let l0: i32 = s_left.parse().unwrap();
        let ls: Vec<i32> = s_right.split(',').map(|x| x.parse().unwrap()).collect();

        ls.iter().for_each(|l| {
            nodes
                .entry(*l)
                .or_insert(NodeInfo::new(&[l0]))
                .add_children(&[l0]);
        });

        nodes
            .entry(l0)
            .or_insert(NodeInfo::new(&ls))
            .add_children(&ls);
        buf.clear();
    }

    println!("{}", solve(nodes));

    Ok(())
}

fn solve(mut nodes: HashMap<i32, NodeInfo>) -> i32 {
    let corner_ids = find_corners(&nodes);

    for (i, corner_id) in corner_ids.iter().enumerate() {
        let mut queue = VecDeque::<i32>::new();
        queue.push_back(*corner_id);
        nodes.get_mut(corner_id).unwrap().distances[i] = 0;

        while let Some(id) = queue.pop_front() {
            let node = nodes.get(&id).unwrap();
            let d = node.distances[i];

            for child in node.children.clone() {
                let child_info = nodes.get_mut(&child).unwrap();
                if child_info.distances[i] > 0 {
                    continue;
                }

                child_info.distances[i] = d + 1;
                queue.push_back(child);
            }
        }
    }

    // println!("{:#?}", nodes);
    // println!("{}", nodes.len());

    for (k, v) in nodes {
        if HashSet::<i32>::from_iter(v.distances).len() == 1 {
            return k;
        }
    }

    panic!("GG");
}

fn find_corners(nodes: &HashMap<i32, NodeInfo>) -> Vec<i32> {
    nodes
        .iter()
        .filter(|(_, v)| v.children.len() == 2)
        .map(|(k, _)| *k)
        .collect()
}
