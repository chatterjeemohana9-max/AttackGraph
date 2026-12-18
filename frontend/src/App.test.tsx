import { render, screen, fireEvent } from "@testing-library/react";
import { describe, it, expect, vi, beforeEach } from "vitest";

import App from "./App";
import { getNetwork } from "./api/client";

vi.mock("./api/client", () => ({
  getNetwork: vi.fn(),
}));

vi.mock("./components/NetworkGraph", () => ({
  default: () => <div>Mock Network Graph</div>,
}));

vi.mock("./components/DetailsPanel", () => ({
  default: () => <div>Mock Details Panel</div>,
}));

const mockedGetNetwork = vi.mocked(getNetwork);

describe("AttackGraph application", () => {
  beforeEach(() => {
    vi.resetAllMocks();
  });

  it("displays the application title", () => {
    mockedGetNetwork.mockImplementation(
      () => new Promise<never>(() => {})
    );

    render(<App />);

    expect(
      screen.getByRole("heading", {
        name: "AttackGraph",
      })
    ).toBeInTheDocument();
  });

  it("displays a loading indicator", () => {
    mockedGetNetwork.mockImplementation(
      () => new Promise<never>(() => {})
    );

    render(<App />);

    expect(
      screen.getByRole("status")
    ).toHaveTextContent("Loading network data...");
  });

  it("handles backend connection failure", async () => {
    mockedGetNetwork.mockRejectedValue(
      new Error("Connection failed")
    );

    render(<App />);

    expect(
      await screen.findByRole("alert")
    ).toHaveTextContent("Unable to connect to the backend");
  });

  it("allows the user to retry a failed connection", async () => {
    mockedGetNetwork.mockRejectedValue(
      new Error("Connection failed")
    );

    render(<App />);

    const retryButton = await screen.findByRole(
      "button",
      { name: "Retry connection" }
    );

    mockedGetNetwork.mockImplementation(
      () => new Promise<never>(() => {})
    );

    fireEvent.click(retryButton);

    expect(mockedGetNetwork).toHaveBeenCalledTimes(2);

    expect(
      screen.getByRole("status")
    ).toHaveTextContent("Loading network data...");
  });
});