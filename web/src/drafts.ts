import { fetchPulls, PullRequest } from "./api";

// Draft pull requests are shown in a second list.
export function fetchDrafts(repo: string): Promise<PullRequest[]> {
  return fetchPulls(repo, true);
}
