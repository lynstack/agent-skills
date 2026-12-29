import { expect, test } from "vitest";
import { FakeS3 } from "./fakes/s3";

test("stores a file", async () => {
  const s3 = new FakeS3();
  await s3.putObject("a.txt", new Uint8Array([1]));
  expect(await s3.getObject("a.txt")).toEqual(new Uint8Array([1]));
});
