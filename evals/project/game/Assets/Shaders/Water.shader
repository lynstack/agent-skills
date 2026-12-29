Shader "Game/Water"
{
    Properties { _Waves ("Waves", 2D) = "bump" {} _Foam ("Foam", 2D) = "white" {} }
    SubShader
    {
        Tags { "RenderType" = "Transparent" "Queue" = "Transparent" "RenderPipeline" = "UniversalPipeline" }
        Pass
        {
            Blend SrcAlpha OneMinusSrcAlpha
            HLSLPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
            TEXTURE2D(_Waves); SAMPLER(sampler_Waves);
            TEXTURE2D(_Foam); SAMPLER(sampler_Foam);
            struct Point { float4 position : SV_POSITION; float2 uv : TEXCOORD0; };

            Point vert(float4 at : POSITION, float2 uv : TEXCOORD0)
            {
                Point point0;
                point0.position = TransformObjectToHClip(at.xyz);
                point0.uv = uv;
                return point0;
            }

            half4 frag(Point p) : SV_Target
            {
                float3 waves = 0;
                for (int i = 1; i <= 12; i++)
                    waves += SAMPLE_TEXTURE2D(_Waves, sampler_Waves, p.uv * i + _Time.y * i * .01).xyz / i;
                float foam = SAMPLE_TEXTURE2D(_Foam, sampler_Foam, p.uv * 8 + waves.xy).r;
                return half4(pow(waves * .2, 2.2) + foam * .3, .9);
            }
            ENDHLSL
        }
    }
}
