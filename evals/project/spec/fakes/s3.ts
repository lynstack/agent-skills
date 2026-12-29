/** Stands in for S3 in the specs. */
export class FakeS3 {
  objects = new Map<string, Uint8Array>();

  async putObject(key: string, body: Uint8Array) {
    this.objects.set(key, body);
  }

  async getObject(key: string) {
    return this.objects.get(key);
  }
}
