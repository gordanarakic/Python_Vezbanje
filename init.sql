--
-- PostgreSQL database dump
--

\restrict muaJYbeUx7YJInFGS0z2dDs9T2sMh77aEGAndLMpSMyieeF8fNFuOTtBVhjY39K

-- Dumped from database version 19.0 (Debian 19.0-2.pgdg13+1)
-- Dumped by pg_dump version 19.0 (Debian 19.0-2.pgdg13+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: devices; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.devices (
    device_id text NOT NULL,
    name text NOT NULL,
    location text NOT NULL,
    device_type text NOT NULL
);


--
-- Name: measurements; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.measurements (
    id bigint NOT NULL,
    device_id text NOT NULL,
    timestamp_utc timestamp with time zone NOT NULL,
    metric_name text NOT NULL,
    value numeric(10,2) NOT NULL
);


--
-- Name: measurements_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.measurements_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: measurements_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.measurements_id_seq OWNED BY public.measurements.id;


--
-- Name: measurements id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.measurements ALTER COLUMN id SET DEFAULT nextval('public.measurements_id_seq'::regclass);


--
-- Data for Name: devices; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.devices (device_id, name, location, device_type) FROM stdin;
router_01	Core A	Site East	router
router_02	Core B	Site East	router
router_03	Edge A	Site West	router
router_04	Edge B	Site West	router
router_05	Spare C	Site North	router
\.


--
-- Data for Name: measurements; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.measurements (id, device_id, timestamp_utc, metric_name, value) FROM stdin;
1	router_01	2026-11-10 09:05:00+00	cpu_usage_pct	22.00
2	router_01	2026-11-10 09:05:00+00	temperature_c	36.00
3	router_01	2026-11-10 09:05:00+00	ingress_mbps	45.00
4	router_02	2026-11-10 09:05:00+00	cpu_usage_pct	37.00
5	router_02	2026-11-10 09:05:00+00	temperature_c	40.00
6	router_02	2026-11-10 09:05:00+00	ingress_mbps	67.00
7	router_03	2026-11-10 09:05:00+00	cpu_usage_pct	52.00
8	router_03	2026-11-10 09:05:00+00	temperature_c	44.00
9	router_03	2026-11-10 09:05:00+00	ingress_mbps	89.00
10	router_04	2026-11-10 09:05:00+00	cpu_usage_pct	67.00
11	router_04	2026-11-10 09:05:00+00	temperature_c	48.00
12	router_04	2026-11-10 09:05:00+00	ingress_mbps	111.00
13	router_01	2026-11-10 09:35:00+00	cpu_usage_pct	25.50
14	router_01	2026-11-10 09:35:00+00	temperature_c	37.20
15	router_01	2026-11-10 09:35:00+00	ingress_mbps	53.50
16	router_02	2026-11-10 09:35:00+00	cpu_usage_pct	41.50
17	router_02	2026-11-10 09:35:00+00	temperature_c	41.20
18	router_02	2026-11-10 09:35:00+00	ingress_mbps	75.50
19	router_03	2026-11-10 09:35:00+00	cpu_usage_pct	57.50
20	router_03	2026-11-10 09:35:00+00	temperature_c	45.20
21	router_03	2026-11-10 09:35:00+00	ingress_mbps	97.50
22	router_04	2026-11-10 09:35:00+00	cpu_usage_pct	73.50
23	router_04	2026-11-10 09:35:00+00	temperature_c	49.20
24	router_04	2026-11-10 09:35:00+00	ingress_mbps	119.50
25	router_01	2026-11-10 10:05:00+00	cpu_usage_pct	29.00
26	router_01	2026-11-10 10:05:00+00	temperature_c	38.50
27	router_01	2026-11-10 10:05:00+00	ingress_mbps	62.00
28	router_02	2026-11-10 10:05:00+00	cpu_usage_pct	46.00
29	router_02	2026-11-10 10:05:00+00	temperature_c	42.50
30	router_02	2026-11-10 10:05:00+00	ingress_mbps	84.00
31	router_03	2026-11-10 10:05:00+00	cpu_usage_pct	59.00
32	router_03	2026-11-10 10:05:00+00	temperature_c	46.50
33	router_03	2026-11-10 10:05:00+00	ingress_mbps	106.00
34	router_04	2026-11-10 10:05:00+00	cpu_usage_pct	76.00
35	router_04	2026-11-10 10:05:00+00	temperature_c	50.50
36	router_04	2026-11-10 10:05:00+00	ingress_mbps	128.00
37	router_01	2026-11-10 10:35:00+00	cpu_usage_pct	32.50
38	router_01	2026-11-10 10:35:00+00	temperature_c	36.00
39	router_01	2026-11-10 10:35:00+00	ingress_mbps	70.50
40	router_02	2026-11-10 10:35:00+00	cpu_usage_pct	50.50
41	router_02	2026-11-10 10:35:00+00	temperature_c	40.00
42	router_02	2026-11-10 10:35:00+00	ingress_mbps	92.50
43	router_03	2026-11-10 10:35:00+00	cpu_usage_pct	64.50
44	router_03	2026-11-10 10:35:00+00	temperature_c	44.00
45	router_03	2026-11-10 10:35:00+00	ingress_mbps	114.50
46	router_04	2026-11-10 10:35:00+00	cpu_usage_pct	78.50
47	router_04	2026-11-10 10:35:00+00	temperature_c	48.00
48	router_04	2026-11-10 10:35:00+00	ingress_mbps	136.50
49	router_01	2026-11-11 09:05:00+00	cpu_usage_pct	36.00
50	router_01	2026-11-11 09:05:00+00	temperature_c	37.20
51	router_01	2026-11-11 09:05:00+00	ingress_mbps	45.00
52	router_02	2026-11-11 09:05:00+00	cpu_usage_pct	51.00
53	router_02	2026-11-11 09:05:00+00	temperature_c	41.20
54	router_02	2026-11-11 09:05:00+00	ingress_mbps	67.00
55	router_03	2026-11-11 09:05:00+00	cpu_usage_pct	66.00
56	router_03	2026-11-11 09:05:00+00	temperature_c	45.20
57	router_03	2026-11-11 09:05:00+00	ingress_mbps	89.00
58	router_04	2026-11-11 09:05:00+00	cpu_usage_pct	81.00
59	router_04	2026-11-11 09:05:00+00	temperature_c	49.20
60	router_04	2026-11-11 09:05:00+00	ingress_mbps	111.00
61	router_01	2026-11-11 09:35:00+00	cpu_usage_pct	39.50
62	router_01	2026-11-11 09:35:00+00	temperature_c	38.50
63	router_01	2026-11-11 09:35:00+00	ingress_mbps	53.50
64	router_02	2026-11-11 09:35:00+00	cpu_usage_pct	55.50
65	router_02	2026-11-11 09:35:00+00	temperature_c	42.50
66	router_02	2026-11-11 09:35:00+00	ingress_mbps	75.50
67	router_03	2026-11-11 09:35:00+00	cpu_usage_pct	71.50
68	router_03	2026-11-11 09:35:00+00	temperature_c	46.50
69	router_03	2026-11-11 09:35:00+00	ingress_mbps	97.50
70	router_04	2026-11-11 09:35:00+00	cpu_usage_pct	87.50
71	router_04	2026-11-11 09:35:00+00	temperature_c	50.50
72	router_04	2026-11-11 09:35:00+00	ingress_mbps	119.50
73	router_01	2026-11-11 10:05:00+00	cpu_usage_pct	43.00
74	router_01	2026-11-11 10:05:00+00	temperature_c	36.00
75	router_01	2026-11-11 10:05:00+00	ingress_mbps	62.00
76	router_02	2026-11-11 10:05:00+00	cpu_usage_pct	60.00
77	router_02	2026-11-11 10:05:00+00	temperature_c	40.00
78	router_02	2026-11-11 10:05:00+00	ingress_mbps	84.00
79	router_03	2026-11-11 10:05:00+00	cpu_usage_pct	73.00
80	router_03	2026-11-11 10:05:00+00	temperature_c	44.00
81	router_03	2026-11-11 10:05:00+00	ingress_mbps	106.00
82	router_04	2026-11-11 10:05:00+00	cpu_usage_pct	90.00
83	router_04	2026-11-11 10:05:00+00	temperature_c	48.00
84	router_04	2026-11-11 10:05:00+00	ingress_mbps	128.00
85	router_01	2026-11-11 10:35:00+00	cpu_usage_pct	46.50
86	router_01	2026-11-11 10:35:00+00	temperature_c	37.20
87	router_01	2026-11-11 10:35:00+00	ingress_mbps	70.50
88	router_02	2026-11-11 10:35:00+00	cpu_usage_pct	64.50
89	router_02	2026-11-11 10:35:00+00	temperature_c	41.20
90	router_02	2026-11-11 10:35:00+00	ingress_mbps	92.50
91	router_03	2026-11-11 10:35:00+00	cpu_usage_pct	78.50
92	router_03	2026-11-11 10:35:00+00	temperature_c	45.20
93	router_03	2026-11-11 10:35:00+00	ingress_mbps	114.50
94	router_04	2026-11-11 10:35:00+00	cpu_usage_pct	92.50
95	router_04	2026-11-11 10:35:00+00	temperature_c	49.20
96	router_04	2026-11-11 10:35:00+00	ingress_mbps	136.50
\.


--
-- Name: measurements_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.measurements_id_seq', 96, true);


--
-- Name: devices devices_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.devices
    ADD CONSTRAINT devices_pkey PRIMARY KEY (device_id);


--
-- Name: measurements measurements_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.measurements
    ADD CONSTRAINT measurements_pkey PRIMARY KEY (id);


--
-- Name: measurements measurements_device_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.measurements
    ADD CONSTRAINT measurements_device_id_fkey FOREIGN KEY (device_id) REFERENCES public.devices(device_id);


--
-- PostgreSQL database dump complete
--

\unrestrict muaJYbeUx7YJInFGS0z2dDs9T2sMh77aEGAndLMpSMyieeF8fNFuOTtBVhjY39K

