Shader "Samples"
{
    SubShader
    {
        Tags { "RenderPipeline" = "UniversalPipeline" }
        Pass
        {
            HLSLPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile _ _MAIN_LIGHT_SHADOWS
            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Shadows.hlsl"

//@ game-graphics-performance/references/unity-urp.md hlsl

            half3 Tone(half3 color)
            {
                const half a = 2.51, b = .03, c = 2.43, d = .59;
//@ game-graphics-performance/references/shaders.md hlsl
                return color;
            }

            struct Corner
            {
                float4 position : SV_POSITION;
                float3 world : TEXCOORD0;
            };

            Corner vert(float4 at : POSITION)
            {
                Corner corner;
                corner.world = TransformObjectToWorld(at.xyz);
                corner.position = TransformWorldToHClip(corner.world);
                return corner;
            }

            half4 frag(Corner corner) : SV_Target
            {
                return half4(Tone(SunShade(corner.world)), 1);
            }
            ENDHLSL
        }
    }
}
