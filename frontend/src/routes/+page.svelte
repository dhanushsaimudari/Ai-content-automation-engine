<script lang="ts">
    // Svelte 5 reactive states
    let topic = $state("");
    let selectedNiche = $state("Educational / Essay");
    let duration = $state(5); // Default 5 minutes
    
    let result = $state<any>(null);
    let error = $state("");
    let loading = $state(false);
    let copiedType = $state("");

    const niches = [
        "Educational / Essay",
        "Tech & Gadgets Reviews",
        "Business & Personal Finance",
        "Motivational & Self-Improvement",
        "Comedy & Entertainment",
        "Gaming & Let's Plays",
        "Travel & Vlogs",
        "Health, Fitness & Diet"
    ];

    async function generateScript() {
        loading = true;
        error = "";
        result = null;
        copiedType = "";

        try {
            const res = await fetch("http://127.0.0.1:8000/generate", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ 
                    topic: topic,
                    niche: selectedNiche,
                    duration: duration
                })
            });

            if (!res.ok) {
                throw new Error("Failed to connect to the Python backend. Is it running?");
            }

            result = await res.json();
        } catch (err: any) {
            error = err.message;
        } finally {
            loading = false;
        }
    }

    // Clipboard feature
    function copyToClipboard(text: string, label: string) {
        navigator.clipboard.writeText(text);
        copiedType = label;
        setTimeout(() => { copiedType = ""; }, 2000);
    }

    function copyEntireScript() {
        if (!result) return;
        let completeText = `NICHE: ${selectedNiche}\nTITLE: ${result.title}\nSEO TAGS: ${result.seo_keywords}\n\n=== CHRONOLOGICAL SCRIPT ===\n`;
        result.script.forEach((scene: any) => {
            completeText += `[${scene.timestamp}]\nVoiceover: ${scene.voiceover}\nVisual Prompt: ${scene.visual_prompt}\n\n`;
        });
        copyToClipboard(completeText, 'all');
    }
</script>

<main style="max-width: 850px; margin: 40px auto; font-family: system-ui, sans-serif; padding: 0 20px; color: #222;">
    <h1 style="border-bottom: 2px solid #eaeaea; padding-bottom: 10px;">🎙️ Global YouTube Script Architect</h1>
    
    <div style="background: #f9f9f9; padding: 20px; border-radius: 8px; border: 1px solid #e0e0e0; margin-bottom: 25px;">
        <div style="margin-bottom: 15px;">
            <label for="topic-input" style="display: block; font-weight: bold; margin-bottom: 5px;">Video Concept / Topic:</label>
            <input 
                id="topic-input"
                type="text" 
                bind:value={topic} 
                placeholder="What is your video about? (e.g., Why housing prices are soaring, How to master Python...)" 
                style="width: 100%; padding: 12px; font-size: 16px; border: 1px solid #ccc; border-radius: 4px; box-sizing: border-box;"
            />
        </div>

        <div style="display: flex; gap: 20px; flex-wrap: wrap; margin-bottom: 20px;">
            <div style="flex: 1; min-width: 250px;">
                <label for="niche-select" style="display: block; font-weight: bold; margin-bottom: 5px;">Content Niche Channel Style:</label>
                <select id="niche-select" bind:value={selectedNiche} style="width: 100%; padding: 12px; font-size: 15px; border: 1px solid #ccc; border-radius: 4px; background: white;">
                    {#each niches as niche}
                        <option value={niche}>{niche}</option>
                    {/each}
                </select>
            </div>

            <div style="flex: 1; min-width: 200px;">
                <label for="duration-range" style="display: block; font-weight: bold; margin-bottom: 5px;">Target Video Duration: <span style="color: #0066cc;">{duration} mins</span></label>
                <div style="display: flex; align-items: center; gap: 10px; margin-top: 10px;">
                    <span style="font-size: 12px; color: #666;">2m</span>
                    <input id="duration-range" type="range" min="2" max="20" bind:value={duration} style="flex: 1; cursor: pointer;" />
                    <span style="font-size: 12px; color: #666;">20m</span>
                </div>
            </div>
        </div>

        <button 
            on:click={generateScript} 
            disabled={loading || !topic}
            style="width: 100%; padding: 14px; font-size: 16px; font-weight: bold; cursor: pointer; background: #ff0000; color: white; border: none; border-radius: 4px; transition: background 0.2s;"
        >
            {loading ? "⚡ Engine is architecting your custom script..." : "🚀 Generate Script Layout"}
        </button>
    </div>

    {#if error}
        <div style="background: #ffebee; color: red; padding: 15px; border-radius: 5px; margin-bottom: 20px;">
            ❌ Backend Server Error: {error}
        </div>
    {/if}

    {#if result}
        <div style="background: #ffffff; border: 1px solid #dcdcdc; padding: 25px; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); position: relative;">
            
            <button 
                on:click={copyEntireScript}
                style="position: absolute; top: 20px; right: 20px; padding: 10px 16px; background: #007bff; color: white; border: none; border-radius: 4px; cursor: pointer; font-weight: bold;"
            >
                {copiedType === 'all' ? '✅ Copied Full Script!' : '📋 Copy Entire Board Data'}
            </button>

            <h2 style="margin-top: 0; max-width: 70%;">🎯 Generated Metadata</h2>
            
            <p style="font-size: 18px;"><strong>🎬 Title Option:</strong> {result.title}
                <button on:click={() => copyToClipboard(result.title, 'title')} style="font-size: 11px; margin-left: 10px; cursor: pointer; background: #fff; border: 1px solid #aaa; padding: 3px 7px; border-radius: 3px;">
                    {copiedType === 'title' ? 'Copied!' : 'Copy'}
                </button>
            </p>
            
            <p><strong>🔑 Optimized Tag Strings:</strong> <code style="background: #eee; padding: 4px 8px; border-radius: 4px; font-size: 14px;">{result.seo_keywords}</code>
                <button on:click={() => copyToClipboard(result.seo_keywords, 'tags')} style="font-size: 11px; margin-left: 10px; cursor: pointer; background: #fff; border: 1px solid #aaa; padding: 3px 7px; border-radius: 3px;">
                    {copiedType === 'tags' ? 'Copied!' : 'Copy'}
                </button>
            </p>
            
            <hr style="margin: 25px 0; border: 0; border-top: 1px solid #eee;" />
            
            <h3>📜 Chronological Scene Progression ({selectedNiche})</h3>
            
            {#each result.script as scene}
                <div style="background: #fcfcfc; padding: 18px; margin-bottom: 15px; border-radius: 6px; border: 1px solid #ebebeb; border-left: 5px solid #ff0000;">
                    <span style="background: #222; color: #fff; padding: 3px 8px; font-size: 12px; font-weight: bold; border-radius: 3px;">⏱️ {scene.timestamp}</span>
                    <p style="font-size: 16px; line-height: 1.6; margin: 12px 0;"><strong>🎙️ Narration Voiceover:</strong> {scene.voiceover}</p>
                    <p style="background: #f1f3f5; padding: 10px; border-radius: 4px; font-size: 13.5px; color: #495057; margin-bottom: 0;">
                        <strong>🎨 Production Visual Context Prompt:</strong> <em>{scene.visual_prompt}</em>
                    </p>
                </div>
            {/each}
        </div>
    {/if}
</main>