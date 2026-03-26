import { NextRequest, NextResponse } from "next/server";
import { spawn } from "child_process";
import path from "path";
import fs from "fs";

const PROJECT_ROOT = process.cwd();

// Allow up to 5 minutes for video generation
export const maxDuration = 300;
export const dynamic = "force-dynamic";

export async function POST(req: NextRequest): Promise<NextResponse> {
  try {
    const body = await req.json();

    const scenes: string[] = body.scenes || [];
    const topic: string = body.topic || "Educational Concept";
    const interest: string = body.interest || "General";

    console.log("=== VIDEO GENERATION REQUEST ===");
    console.log("Topic:", topic);
    console.log("Interest:", interest);
    console.log("Scenes:", scenes.length);

    // Write output.json so run_pipeline.py picks up live data
    const pipelineInput = {
      concept: topic,
      interest: interest,
      explanation: {
        storyboard: scenes.filter((s) => s.trim().length > 0),
      },
    };

    const outputPath = path.join(PROJECT_ROOT, "output.json");
    fs.writeFileSync(outputPath, JSON.stringify(pipelineInput, null, 2), "utf-8");
    console.log("Written output.json with", scenes.length, "scenes");

    // Run the Python pipeline and wait for it to finish
    await new Promise<void>((resolve, reject) => {
      const proc = spawn("python", ["run_pipeline.py"], {
        cwd: PROJECT_ROOT,
        stdio: "pipe",
      });

      // Stream Python logs to the Next.js console in real-time
      proc.stdout.on("data", (data) => process.stdout.write("[PY] " + data));
      proc.stderr.on("data", (data) => process.stderr.write("[PY-ERR] " + data));

      proc.on("close", (code) => {
        if (code === 0) {
          console.log("Pipeline completed successfully");
          resolve();
        } else {
          reject(new Error(`Pipeline exited with code ${code}`));
        }
      });

      proc.on("error", (err) => {
        console.error("Spawn error:", err);
        reject(err);
      });
    });

    // Verify the output file was actually created
    const videoPath = path.join(PROJECT_ROOT, "public", "final_video.mp4");
    if (!fs.existsSync(videoPath) || fs.statSync(videoPath).size < 1000) {
      return NextResponse.json(
        { error: "Video file was not generated properly" },
        { status: 500 }
      );
    }

    return NextResponse.json({
      videoUrl: `/final_video.mp4?t=${Date.now()}`,
      message: "Video generated successfully",
    });
  } catch (err: any) {
    console.error("Video generation error:", err?.message || err);
    return NextResponse.json(
      { error: "Video generation failed", detail: err?.message || "Unknown error" },
      { status: 500 }
    );
  }
}
